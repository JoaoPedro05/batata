# Prompt para continuar no Claude Code local

Copie tudo abaixo da linha e cole no Claude Code local.

---

Estou continuando um trabalho que comecei no Claude Code na nuvem. Tudo está no meu Google Drive, na pasta `G:\Meu Drive\Wellhub rodadas - backup Claude\` (na web: https://drive.google.com/drive/folders/14jjlpMalBfa_cEl3due0aCpU9QHt4SSd):

- `Backup_Rodadas_Wellhub.xlsx`: o backup atual, para uma apresentação do banco onde faço estágio.
- `gera_backup_wellhub.py`: o script que gera esse xlsx. Uso: `python gera_backup_wellhub.py <modelo.xlsx> <saida.xlsx>`.
- `Investidores por rodada Wellhub.md`: relatório da pesquisa sobre os investidores de cada rodada.
- `notas\`: as 4 notas de pesquisa por trás do relatório (seed_2014, 2015_2016, 2017_2023, investor_side).
- `HISTORICO.md`: resumo do que foi decidido na conversa até aqui.

Leia o `HISTORICO.md` e o relatório antes de mexer em qualquer coisa. Trabalhe direto nessa pasta do Drive: para regerar o backup, rode o script com o modelo abaixo e salve a saída na mesma pasta, numa versão nova (ex.: `Backup_Rodadas_Wellhub_v2.xlsx`), sem apagar a anterior.

## Formato do backup (não mudar)

- Segue o modelo de backup do meu Drive: `G:\Meu Drive\03_Carreira & Projetos\03.02_BTG_Challenge\_kit\modelo_backup\Modelo_Backup_SPJ_referencia.xlsx` (regras no `README.md` da mesma pasta). O script copia os estilos célula a célula desse modelo.
- Título SEM "SPJ Capital" (este backup é para o banco): "Backup Rodadas de Investimento Wellhub".
- Bem objetivo: um bloco só, rodadas nas colunas (Series A a F), linhas Data / Tamanho da rodada (US$ mi) / Líder / Outros participantes / Valuation post-money (US$ bi) / Fonte primária / Imprensa / Imprensa 2, com links clicáveis.
- Só fontes primárias (empresa, investidor, SEC) ou grande imprensa. Agregador (Crunchbase, Forge, PitchBook) só com nota de rodapé "¹" e explicado nas Notas. "n.d." como texto para o que não foi divulgado.

## Onde paramos

Eu ia abrir no navegador cópias antigas (Wayback Machine) dos sites dos investidores, para ver se já listavam a Gympass como investida. Na nuvem o web.archive.org recusava a conexão; daqui deve funcionar. Tarefas:

1. Abrir as cópias abaixo (com WebFetch, ou eu abro e te mando o texto) e verificar se a Gympass aparece como investida:
   - Atomico, portfólio, 11/05/2015: http://web.archive.org/web/20150511020058/http://www.atomico.com:80/portfolio
   - Atomico, página da Gympass (cópia mais antiga, 23/02/2016): http://web.archive.org/web/20160223001846/http://www.atomico.com:80/portfolio/gympass
   - Atomico, portfólio, 04/09/2016: http://web.archive.org/web/20160904115004/http://www.atomico.com:80/portfolio
   - Valor, empresas, 26/03/2016: http://web.archive.org/web/20160326011606/http://valorcapitalgroup.com/companies/
   - Valor, página inicial, 08/02/2014: http://web.archive.org/web/20140208182708/http://www.valorcapitalgroup.com:80/
   - Redpoint eventures, portfólio, 10/01/2016: http://web.archive.org/web/20160110164143/http://www.eventures.vc:80/portfolio/
   - Redpoint eventures, página inicial, 27/05/2015: http://web.archive.org/web/20150527014348/http://www.eventures.vc/
   - Kaszek, página inicial, 17/12/2014: http://web.archive.org/web/20141217224408/http://kaszekventures.com/
   - Kaszek, portfólio, 17/07/2017: http://web.archive.org/web/20170717130120/https://www.kaszek.com/portfolio
   - Provence Capital, 22/10/2016: http://web.archive.org/web/20161022075008/http://provencecapital.com/
   - General Atlantic, página da Gympass, 05/01/2018: http://web.archive.org/web/20180105040038/http://www.generalatlantic.com:80/portfolio/gympass
   Use também a API https://archive.org/wayback/available?url=<site>&timestamp=<AAAAMMDD> para achar outras datas.
2. O que procurar: se o Atomico já listava a Gympass em mai/2015 (confirmaria a entrada na Series A); se a página da Gympass no Atomico traz data ou sócio no conselho; se Redpoint e Valor listavam a Gympass antes de jun/2016; se a Provence Capital lista a Gympass.
3. Com o que achar, atualizar `gera_backup_wellhub.py` (líder e participantes das Series A e B, notas ¹) e regerar o xlsx. Mostrar o que mudou antes de salvar por cima.
4. Opcional: ficha cadastral completa na JUCESP da GPBR Participações Ltda (CNPJ 15.664.649/0001-84), que pode mostrar os sócios das rodadas de 2012 a 2015.
