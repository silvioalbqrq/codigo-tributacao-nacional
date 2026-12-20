# Regenera dados.js a partir da planilha (Markdown UTF-8 do arquivo oficial).
# Uso: python gerar_dados.py [caminho-do-md]
import json, pathlib, sys

src = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path(
    r"C:\Users\Acer Aspire 5\Downloads\TEMP\ANEXO_B-NBS2-LISTA_SERVICO_NACIONAL-SNNFSe-v1.01-20260122.md")
rows = []
for line in src.read_text(encoding="utf-8").splitlines():
    cells = [c.strip() for c in line.strip().strip("|").split("|")] if line.startswith("|") else []
    if len(cells) == 5 and cells[1].isdigit():
        cod, item, sub, desd, desc = cells
        codigo = "" if cod == "NaN" else str(int(float(cod))).zfill(6)  # 10101.0 -> "010101"
        rows.append([codigo, int(item), int(sub), int(desd), desc])
assert len(rows) == 580 and sum(1 for r in rows if r[0]) == 338, (len(rows), sum(1 for r in rows if r[0]))
out = pathlib.Path(__file__).with_name("dados.js")
out.write_text("window.TRIBUTACAO=" + json.dumps(rows, ensure_ascii=False, separators=(",", ":")) + ";\n", encoding="utf-8")
print(f"{out.name}: {len(rows)} linhas, {sum(1 for r in rows if r[0])} códigos nacionais")
