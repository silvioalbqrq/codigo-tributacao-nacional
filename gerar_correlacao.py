# Regenera correlacao.js (Anexo VIII: item LC 116 -> subitens NBS) a partir do .xlsx oficial.
# Uso: python gerar_correlacao.py [caminho-do-xlsx]   (requer openpyxl)
import json, pathlib, sys
import openpyxl

src = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path(
    r"C:\Users\Acer Aspire 5\Downloads\anexo_viii-tabela-correlacao-v01-02-00-20261026.xlsx")
ws = openpyxl.load_workbook(src, read_only=True, data_only=True)["tabela geral"]
rows, item, item_desc, todos_itens = [], "", "", {}
for r in ws.iter_rows(min_row=2, values_only=True):
    if r[0] is not None:
        item, item_desc = str(r[0]).strip(), str(r[1] or "").strip()
        todos_itens[item] = item_desc
    if r[2] is None:  # linha sem código NBS (só cClassTrib/indop): sem subitem a mostrar
        continue
    rows.append([item, item_desc, str(r[2]).strip(), str(r[3] or "").strip()])
uniq = list({(r[0], r[2]): r for r in rows}.values())  # dedup (item, NBS): fica o 1º
assert len(uniq) == 997, len(uniq)
com_nbs = {r[0] for r in uniq}
marcadores = [[it, desc, "", ""] for it, desc in todos_itens.items() if it not in com_nbs]
assert len(marcadores) == 1, marcadores  # 99.01.01: item sem nenhum subitem NBS na planilha
uniq += marcadores
out = pathlib.Path(__file__).with_name("correlacao.js")
out.write_text("window.CORRELACAO=" + json.dumps(uniq, ensure_ascii=False, separators=(",", ":")) + ";\n", encoding="utf-8")
print(f"{out.name}: {len(uniq)} pares item x subitem NBS")
