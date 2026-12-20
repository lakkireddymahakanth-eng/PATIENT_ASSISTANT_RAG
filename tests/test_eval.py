from evals.run import read_jsonl, reviewed_golden_rows


def test_unreviewed_golden_rows_are_not_evaluation_labels(tmp_path) -> None:
    path = tmp_path / "golden.jsonl"
    path.write_text(
        '{"question":"draft","needs_review":true}\n{"question":"verified","needs_review":false}',
        encoding="utf-8",
    )
    rows = read_jsonl(path)

    assert [row["question"] for row in reviewed_golden_rows(rows)] == ["verified"]
