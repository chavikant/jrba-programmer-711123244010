import pytest

import algorithms
import billing
import models
import vps


def test_binary_search_finds_item():
    assert algorithms.binary_search([3, 8, 15, 21], 15) == 2


def test_standard_parcel_charge():
    p = models.make_parcel("VPS1001", "Sri Ganesh Stores", "Madurai", 2.5, "standard")
    assert p.charge() == 100


def test_round_up_kg_rounds_up():
    assert billing.round_up_kg(2.3) == 3


def test_summary_command(capsys):
    assert vps.main(["summary", "data/bookings.csv"]) == 0
    assert "Valid bookings: 11" in capsys.readouterr().out


# ---- my own tests below ----
def test_chargeable_weight():
    assert billing.chargeable_weight(2, 40, 30, 20) == 5
    assert billing.chargeable_weight(7.2, 10, 10, 10) == 8

def test_parse_amount():
    assert billing.parse_amount("Rs 1,250") == 1250
    assert billing.parse_amount(" 980 ") == 980


# AI-assisted (ChatGPT); verification pending.
def test_discount_boundaries():
    assert billing.discount_percent(4999) == 0
    assert billing.discount_percent(5000) == 5
    assert billing.discount_percent(19999) == 5
    assert billing.discount_percent(20000) == 10

# AI-assisted (ChatGPT); verification pending.
def test_add_line_independent_lists():
    first = billing.add_line("Parcel VPS1001", 100)
    second = billing.add_line("Parcel VPS1002", 90)

    assert len(first) == 1
    assert len(second) == 1
    assert second[0]["amount"] == 90

# AI-assisted (ChatGPT); verification pending.
def test_invoice_total():
    result = billing.invoice_total([
        {"amount": 3000},
        {"amount": 2500}
    ])

    assert result == {
        "subtotal": 5500,
        "discount": 275,
        "gst": 940,
        "total": 6165
    }

def test_binary_search_missing():
    assert algorithms.binary_search([1, 3, 5], 4) == -1


def test_merge_sort():
    assert algorithms.merge_sort([5, 2, 8, 1]) == [1, 2, 5, 8]


def test_find_duplicates():
    assert algorithms.find_duplicates(["A", "B", "A", "C", "B"]) == ["A", "B"]


# AI-assisted (ChatGPT); verification pending.
def test_invalid_parcel_weight():
    with pytest.raises(ValueError):
        models.make_parcel("VPS1001", "Shop", "Madurai", 35, "standard")


def test_fragile_inheritance():
    p = models.make_parcel("VPS1003", "Shop", "Karur", 12, "fragile")
    assert isinstance(p, models.StandardParcel)
    assert p.charge() == 305


def test_invalid_status():
    p = models.make_parcel("VPS1001", "Shop", "Madurai", 2, "standard")
    with pytest.raises(models.InvalidStatusError):
        p.mark_returned()


# AI-assisted (ChatGPT); verification pending.
def test_rejected_line_numbers():
    hub, rejected = vps.load_bookings("data/bookings.csv")
    assert len(hub) == 11
    assert [r["line"] for r in rejected] == [5, 9, 10, 12, 13, 18, 20]


def test_export_json(tmp_path):
    output = tmp_path / "report.json"
    assert vps.main(["export", "data/bookings.csv", str(output)]) == 0
    assert output.exists()


def test_missing_file(capsys):
    assert vps.main(["summary", "missing.csv"]) == 1
    assert "Error: file not found: missing.csv" in capsys.readouterr().err


# AI-assisted (ChatGPT); verification pending.
def test_empty_invoice():
    assert billing.invoice_total([]) == {
        "subtotal": 0,
        "discount": 0,
        "gst": 0,
        "total": 0
    }


def test_single_line_invoice():
    assert billing.invoice_total([{"amount": 4000}])["total"] == 4720


