"""Small provenance graph rendering helpers for the ingestion dashboard."""

from html import escape


def ingestion_graph_svg(source_name: str, chunk_ids: list[str], limit: int = 12) -> str:
    """Render a source-to-chunk provenance graph as a self-contained SVG."""
    shown_ids = chunk_ids[:limit]
    width = 920
    card_width = 170
    card_height = 54
    gap = 18
    columns = 4
    rows = max(1, (len(shown_ids) + columns - 1) // columns)
    height = 152 + rows * 76
    source_x = 24
    source_y = 32
    source_mid_x = source_x + card_width / 2
    source_bottom = source_y + card_height
    chunks = []

    for index, chunk_id in enumerate(shown_ids):
        row, column = divmod(index, columns)
        x = 260 + column * (card_width + gap)
        y = 110 + row * 76
        chunks.append((x, y, chunk_id))

    paths = "".join(
        f'<path d="M {source_mid_x} {source_bottom} C {source_mid_x} {source_bottom + 25}, '
        f'{x + card_width / 2} {y - 25}, {x + card_width / 2} {y}" '
        'fill="none" stroke="#9bb5d1" stroke-width="2" />'
        for x, y, _ in chunks
    )
    chunk_cards = "".join(
        f'<g><rect x="{x}" y="{y}" width="{card_width}" height="{card_height}" rx="12" '
        'fill="#eef5ff" stroke="#9bb5d1" />'
        f'<text x="{x + 14}" y="{y + 22}" class="label">Chunk</text>'
        f'<text x="{x + 14}" y="{y + 40}" class="small">{escape(chunk_id[:20])}</text></g>'
        for x, y, chunk_id in chunks
    )
    extra = len(chunk_ids) - len(shown_ids)
    extra_text = (
        f'<text x="260" y="{height - 16}" class="small">+ {extra} more chunks in this source</text>'
        if extra > 0 else ""
    )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="100%" height="{height}"
        viewBox="0 0 {width} {height}" role="img" aria-label="Source and chunk provenance graph">
      <style>text {{ font-family: Arial, sans-serif; fill: #18324f; }}
      .label {{ font-weight: 700; font-size: 13px; }} .small {{ font-size: 11px; fill: #52677d; }}</style>
      <rect width="100%" height="100%" rx="16" fill="#fbfdff" />
      {paths}
      <g><rect x="{source_x}" y="{source_y}" width="{card_width}" height="{card_height}" rx="12"
        fill="#e6f4ec" stroke="#81b99a" />
        <text x="{source_x + 14}" y="{source_y + 22}" class="label">Source document</text>
        <text x="{source_x + 14}" y="{source_y + 40}" class="small">{escape(source_name[:20])}</text></g>
      {chunk_cards}{extra_text}
    </svg>"""
