"""Đọc bảng kết quả trả về từ cổng Dịch vụ công.

Ba nguồn dữ liệu trả về bảng khác nhau. Thứ tự cột thật trên cổng:

ETAX — ``/tchs/thuedientu`` (11 cột)::

    0 STT | 1 Mã giao dịch | 2 Tờ khai/Phụ lục | 3 Kỳ tính thuế | 4 Loại tờ khai
    5 Lần nộp | 6 Lần bổ sung | 7 Ngày nộp | 8 Nơi nộp
    9 Tiến trình giải quyết (Trạng thái) | 10 Thao tác

DVC — ``/ho-so/search`` (13 cột)::

    0 STT | 1 Thao tác | 2 Mã hồ sơ | 3 Tên TTHC | 4 Tờ khai | 5 Kỳ tính thuế
    6 Loại tờ khai | 7 Lần nộp bổ sung | 8 Lần nộp | 9 Cơ quan thuế tiếp nhận
    10 Ngày nộp | 11 Trạng thái | 12 Hồ sơ đính kèm

ETAX_LEGACY — trang Thuế điện tử cũ ``thuedientu.gdt.gov.vn`` (12 cột)::

    0 STT | 1 Mã giao dịch | 2 Tờ khai/Phụ lục | 3 Kỳ tính thuế | 4 Loại tờ khai
    5 Lần nộp | 6 Lần bổ sung | 7 Ngày nộp | 8 (trống)
    9 Nơi nộp | 10 Trạng thái | 11 Thao tác (link downloadTkhai)

Mã hồ sơ ưu tiên lấy từ thuộc tính ``data-ma-ho-so`` của nút "Thao tác" vì đó
là dữ liệu cổng dùng cho các lệnh AJAX.
"""

from __future__ import annotations

import re
from typing import Any

from bs4 import BeautifulSoup, Tag

from .constants import ALL_SOURCES, SOURCE_DVC, SOURCE_ETAX, SOURCE_ETAX_LEGACY
from .csrf import attribute
from .models import CaseRecord
from .table_contracts import (
    SCHEMAS,
    SKIP_NON_DATA,
    TableParse,
    TableSchema,
    legacy_metadata_row,
    parse_table,
)

ETAX_MIN_CELLS = 10
DVC_MIN_CELLS = 12
ETAX_LEGACY_MIN_CELLS = 11
SOURCES = (SOURCE_ETAX, SOURCE_DVC)
LEGACY_RESULT_TABLE_ID = "data_content_onday"


def legacy_message_id(row_html: str, event: str = "downloadTkhai") -> str:
    """Lấy mã hồ sơ từ lệnh ``downloadTkhai('...')`` trong một hàng bảng legacy."""
    match = re.search(rf"{event}\(\s*['\"]([^'\"]+)['\"]", row_html)
    return match.group(1) if match else ""


def legacy_transaction_id(row_html: str) -> str:
    """Lấy ``ctMaGDich`` từ lệnh ``thongBao('...')`` của hàng legacy.

    Cột "Tải thông báo" gọi ``thongBao(ctMaGDich)``; mã này **khác**
    ``messageId`` dùng để tải tờ khai, nên phải đọc riêng từ chính hàng đó
    trước khi mở danh sách thông báo đính kèm.
    """
    match = re.search(r"thongBao\(\s*['\"]([^'\"]+)['\"]", row_html, re.I)
    return match.group(1) if match else ""


def legacy_transaction_ids(html: str) -> dict[str, str]:
    """Bản đồ ``mã hồ sơ → ctMaGDich`` của bảng kết quả legacy.

    Dùng trước khi gọi operation ``viewTBao``; hồ sơ không có liên kết thông
    báo sẽ không xuất hiện trong bản đồ và được bỏ qua an toàn.
    """
    soup = BeautifulSoup(html, "lxml")
    table = soup.find("table", id=LEGACY_RESULT_TABLE_ID)
    if table is None:
        return {}
    mapping: dict[str, str] = {}
    for row in table.find_all("tr"):
        row_html = str(row)
        case_id = legacy_message_id(row_html)
        transaction_id = legacy_transaction_id(row_html)
        if transaction_id and not case_id:
            cells = direct_cells(row)
            if len(cells) >= ETAX_LEGACY_MIN_CELLS and legacy_metadata_row(row, cells):
                case_id = cells[1]
        if case_id and transaction_id:
            mapping.setdefault(case_id, transaction_id)
    return mapping


def _check_source(source: str) -> None:
    """Chặn nguồn lạ.

    Không có bước này thì một nguồn mới (hoặc tên sai chính tả) sẽ lặng lẽ được
    đọc như DVC và cho ra hồ sơ sai cột thay vì báo lỗi ngay.
    """
    if source not in ALL_SOURCES:
        raise ValueError(
            f"Nguồn dữ liệu không hợp lệ: {source!r}. Chỉ có {', '.join(ALL_SOURCES)}"
        )


def direct_cells(row: Tag) -> list[str]:
    """Lấy text của các ``<td>`` trực tiếp trong một hàng."""
    return [cell.get_text(" ", strip=True) for cell in row.find_all("td", recursive=False)]


def case_id_from_row(row: Tag, cells: list[str], fallback_index: int) -> str:
    marker = row.find(lambda tag: tag.has_attr("data-ma-ho-so"))
    if marker:
        value = attribute(marker, "data-ma-ho-so")
        if value.strip():
            return value.strip()
    if len(cells) > fallback_index:
        return cells[fallback_index].strip()
    return ""


def etax_record(cells: list[str], case_id: str) -> CaseRecord | None:
    """Đọc một hàng bảng ETAX (11 cột) thành hồ sơ."""
    if not case_id or len(cells) < ETAX_MIN_CELLS:
        return None
    return CaseRecord(
        ma_ho_so=case_id,
        nguon=SOURCE_ETAX,
        to_khai=cells[2],
        ky_tinh_thue=cells[3],
        loai_to_khai=cells[4],
        lan_nop=cells[5],
        lan_bo_sung=cells[6],
        ngay_nop=cells[7],
        noi_nop=cells[8],
        trang_thai=cells[9],
    )


def dvc_record(cells: list[str], case_id: str) -> CaseRecord | None:
    """Đọc một hàng bảng DVC (13 cột) thành hồ sơ."""
    if not case_id or len(cells) < DVC_MIN_CELLS:
        return None
    return CaseRecord(
        ma_ho_so=case_id,
        nguon=SOURCE_DVC,
        ten_tthc=cells[3],
        to_khai=cells[4],
        ky_tinh_thue=cells[5],
        loai_to_khai=cells[6],
        lan_bo_sung=cells[7],
        lan_nop=cells[8],
        noi_nop=cells[9],
        ngay_nop=cells[10],
        trang_thai=cells[11],
        ho_so_dinh_kem=cells[12] if len(cells) > 12 else "",
    )


def etax_legacy_record(cells: list[str], row: Tag) -> Any:
    """Đọc một hàng bảng legacy (12 cột) thành hồ sơ.

    Giữ mã giao dịch để tra cứu khi cổng không có nút tải tờ khai.
    """
    if len(cells) < ETAX_LEGACY_MIN_CELLS:
        return SKIP_NON_DATA
    row_html = str(row)
    case_id = legacy_message_id(row_html)
    if not case_id and not legacy_metadata_row(row, cells):
        return SKIP_NON_DATA if not cells[1] or not cells[2] else None
    if case_id and cells[1] != case_id:
        return None
    return CaseRecord(
        ma_ho_so=cells[1],
        download_status="available" if case_id else "unavailable",
        nguon=SOURCE_ETAX_LEGACY,
        to_khai=cells[2],
        ky_tinh_thue=cells[3],
        loai_to_khai=cells[4],
        lan_nop=cells[5],
        lan_bo_sung=cells[6],
        ngay_nop=cells[7],
        noi_nop=cells[9],
        trang_thai=cells[10],
    )


def parse_records(html: str, source: str) -> list[CaseRecord]:
    """Compatibility list adapter; portal/pipeline use parse_record_table diagnostics."""
    return parse_record_table(html, source).records


def parse_record_table(html: str, source: str, *, schema: TableSchema | None = None) -> TableParse:
    _check_source(source)
    def decode(row: Tag, cells: list[str]):
        if source == SOURCE_ETAX_LEGACY:
            return etax_legacy_record(cells, row)
        if source == SOURCE_ETAX:
            case_id = case_id_from_row(row, cells, fallback_index=1)
            if not case_id:
                return SKIP_NON_DATA
            if cells[1] != case_id:
                return None
            record = etax_record(cells, case_id)
            action = cells[10]
        else:
            case_id = case_id_from_row(row, cells, fallback_index=2)
            if not case_id:
                return SKIP_NON_DATA
            if cells[2] != case_id:
                return None
            record = dvc_record(cells, case_id)
            action = cells[1]
        # A detail button can lead to a primary ZIP even with zero attachments.
        if record and action.casefold() in {"", "-", "—", "không có tệp", "không có file"}:
            if not row.select_one("[data-ma-ho-so], [onclick], a[href], button"):
                record.download_status = "unavailable"
        return record
    return parse_table(html, schema or SCHEMAS[source], decode, lambda record: record.ma_ho_so)


def _int_attribute(soup: BeautifulSoup, element_id: str, attribute_name: str) -> int | None:
    element = soup.find(id=element_id)
    if element is None:
        return None
    value = attribute(element, attribute_name).strip()
    return int(value) if value.isdigit() else None


def page_count(html: str, source: str) -> int | None:
    """Tổng số trang của kết quả tra cứu, ``None`` nếu cổng không cho biết."""
    _check_source(source)
    soup = BeautifulSoup(html, "lxml")
    if source == SOURCE_ETAX:
        return _int_attribute(soup, "goToPage_tdt", "max")

    total = soup.find(id="totalPage")
    if total and total.get_text(strip=True).isdigit():
        return int(total.get_text(strip=True))
    return _int_attribute(soup, "gotoPageInput", "max")


__all__ = [
    "DVC_MIN_CELLS",
    "ETAX_LEGACY_MIN_CELLS",
    "ETAX_MIN_CELLS",
    "LEGACY_RESULT_TABLE_ID",
    "SOURCES",
    "case_id_from_row",
    "direct_cells",
    "dvc_record",
    "etax_legacy_record",
    "etax_record",
    "legacy_message_id",
    "legacy_transaction_id",
    "legacy_transaction_ids",
    "page_count",
    "parse_records",
]
