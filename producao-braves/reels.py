# configuração dos Reels: (id, título/gancho, setores, gatilhos palavra->setor, peças [(ini, fim, setor_fixo|None)])
REELS = [
 ("r00_apresentacao", "QUEM SOU EU", ["APRESENTAÇÃO", "PLANO DIRETOR", "PRÓXIMOS 10 ANOS"],
   {"peço": 1, "dez": 2}, [(0.0, 6.1, 0), (10.35, 11.76, 1), (13.0, 38.1, None)]),
 ("r01_crescimento", "3 MIL PESSOAS EM 10 ANOS", ["POPULAÇÃO", "MORADIA", "SANEAMENTO", "MOBILIDADE"],
   {"moradia": 1, "saneamento": 2, "mobilidade": 3}, [(38.9, 60.1, None), (60.4, 69.7, None)]),
 ("r02_tecnica", "NÃO DÁ PARA IGNORAR A TÉCNICA", ["TÉCNICA", "EMPIRISMO", "PLANO DIRETOR"],
   {"empirismo": 1, "empírico": 1, "plano": 2}, [(70.0, 93.6, None), (94.6, 110.4, None)]),
 ("r03_lote10x20", "LOTE 10x20: O QUE O PLANO PREVÊ", ["LOTEAMENTO", "FOSSA", "ÁREA PERMEÁVEL"],
   {"fossa": 1, "permeável": 2}, [(113.9, 163.8, None)]),
 ("r04_zoneamento", "ZONEAMENTO E TRÂNSITO", ["ZONEAMENTO", "MOBILIDADE"],
   {"magalhães": 1}, [(164.0, 193.3, None), (202.5, 207.3, None)]),
 ("r05_industria", "INDÚSTRIA PERTO DE BAIRROS", ["CRESCIMENTO", "SETOR INDUSTRIAL", "QUALIDADE DO AR"],
   {"industrial": 1, "respira": 2}, [(213.4, 238.4, None)]),
 ("r06_fossa_poco", "FOSSA E POÇO: 15 METROS", ["FOSSA E POÇO", "NORMA NBR", "APROVAÇÃO"],
   {"nbr": 1, "aprovação": 2}, [(287.0, 319.4, None)]),
 ("r07_torres", "TORRES E OBRAS AO LADO DE CASAS", ["TORRES DE TRANSMISSÃO", "GRANDES OBRAS", "CRESCIMENTO"],
   {"prédios": 1, "cidade": 2}, [(320.1, 356.5, None), (371.6, 381.2, None)]),
 ("r08_resumo", "O QUE O PLANO DIRETOR PREVÊ", ["POPULAÇÃO", "TÉCNICA", "ZONEAMENTO", "INDÚSTRIA", "SANEAMENTO"],
   {}, [(38.9, 49.3, 0), (70.0, 74.2, 1), (164.0, 175.1, 2), (213.4, 226.2, 3), (287.0, 304.4, 4)]),
]
REPL = {"força": "fossa", "fossa.": "fossa."}
