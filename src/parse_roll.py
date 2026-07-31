import re

def parse_roll_line(line: str):
    # Поддерживаем разные тире: – (en dash), - (hyphen)
    pattern = r'^\s*(\d+)\s*[-–]\s*(\d+):\s*(.+?)(\s*\[[^\]]*\])?\s*$'
    m = re.match(pattern, line.strip())
    if not m:
        return None

    start, end, value, tags_raw = m.groups()
    tags = []
    if tags_raw:
        tags = re.findall(r'\[([^\]]+)\]', tags_raw)

    return {
        "roll_range": [int(start), int(end)],
        "value": value.strip(),
        "tags": tags
    }

if __name__ == "__main__":
    test_lines = [
        "1–3: Пещера [FIRE][ANOMALY]",
        "4-6: Руины [STONE][TRAP]",
        "7-9: Лес [WET][MONSTER]",
        "10 - 12: Храм"
    ]
    for l in test_lines:
        print(l, "->", parse_roll_line(l))
