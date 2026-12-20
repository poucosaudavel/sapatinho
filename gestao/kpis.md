# KPIs e objetivos do Sapatinho até 20 dez 2026

Gerido pelo gestor (`/gestor`). Revê-se **todas as segundas-feiras** com os números que o Diogo enviar. Atualizado a 30 out 2026; números de 21 nov 2026 (gestor).

Regra: só há metas com número quando há dados reais por trás. As metas de resultado ficam «a definir» até haver a primeira medição; os valores do `seo.md` são estimativas e estão marcados como tal.

Estado: **em linha**, **em risco** (a meta falha se nada mudar), **falhou**, **cumprido**, **sem dados**.

## 1. Trabalho (depende de nós; metas firmes)

| KPI | Meta | Prazo | Atual (30 out) | Estado |
| --- | --- | --- | --- | --- |
| Páginas novas ou melhoradas publicadas no site | 8 (/criar, engraçadas, 20 €, 15 €, colegas no guia da empresa, última hora, homem, mulher) | 15 nov | 3 prontas (/criar, engraçadas, 20 €), à espera do deploy | em linha |
| Dessas páginas, com indexação pedida no Search Console | 8 de 8, no dia em que são publicadas | 15 nov | 0 | em linha |
| Dias com publicações agendadas no Meta | todos os dias de 31 out a 20 dez (51 dias) | nov: 2 nov; dez: ~21 nov | sem dados | sem dados |
| Links reais de outros sites para o Sapatinho | 10 a 15 | 30 nov | 12 nov: **1 publicado** (TechBit, artigo de 9 nov, 4 links sem nofollow) | em risco |
| Revisão de preços em todos os guias | feita | 1 dez | por fazer | em linha |

## 2. Resultados (dependem do Google e das pessoas)

| KPI | Fonte (quem envia) | Meta | Prazo | Atual | Estado |
| --- | --- | --- | --- | --- | --- |
| Cliques do Google | Search Console (Diogo) | cerca de 1 000 entre 1 e 20 dez (**estimativa** do `seo.md`; revê-se a 16 nov) | 20 dez | 23 nov: **15–21 nov 0 cliques / 7 impressões / CTR 0 % / posição 58,3** (dados só até 21 nov; por dia 15 nov 0/0, 16 0/3, 17 0/0, 18 0/2, 19 0/0, 20 0/1, 21 0/1). Semana anterior 8–14 nov: 21 cliques → **−100 %**. Sem recuperação. 28 dias (25 out–21 nov): 59 / 1,51 mil / 3,9 % / 12,2. Pesquisas 7 dias: «amigo secreto» 0/3 (posição 87,3), «amigo secreto natal» 0/1, «sorteio amigo secreto email» 0/1 | falhou (se nada mudar) |
| Pesquisas na primeira página (posição média ≤ 10) | Search Console (Diogo) | 10 (**estimativa** do `seo.md`; revê-se a 16 nov) | 1 dez | 4 (28 out–3 nov): «prendas engraçadas até 5€» 8,5 (4 cliques), «prendas amigo secreto engraçadas» 9,0, «roleta amigo secreto» 9,3, «roleta de amigo secreto» 7,3. «prendas amigo secreto» 44,7; guia de ideias 39,1 | em linha (cedo) |
| Sorteios feitos por semana | `/painel` (Diogo) | a definir a 16 nov, a partir das semanas de novembro | 20 dez | 23 nov (gestor, painel 7:50): **semana 16–22 nov: 27 sorteios reais** (9–15 nov: 5). 22 nov **22 sorteios / 163 convites / 55 sortearam**; 21 nov 2 / 27 / 23; 23 nov até 7:50 0 / 0 / 4. Total do painel 48 / 347 / 230 | sem dados (meta pelo gestor) |
| Convites abertos e sorteados (sorteados ÷ convites) | `/painel` (Diogo) | a definir a 16 nov | 20 dez | 23 nov: painel **66 %** (230 de 347). A descida (93 % a 22 nov) é porque o limite diário de segundos emails (55) foi atingido a 22 nov; muita gente ainda não sorteou. Brevo 16–23 nov: 392 enviados, 96,94 % entregues, aberturas estimadas 69 % | em risco (limite de 55) |
| Cliques nos links da Amazon | Amazon Associados (Diogo) | a definir a 16 nov | 20 dez | 23 nov: **21 cliques em novembro**, 0 pedidos, conversão 0 %; 22 cliques nos últimos 30 dias (atualizado 23 nov). Últimos 7 dias: sem dados diretos (19 nov eram 15 em novembro → +6 de 19 a 22 nov) | sem dados (meta pelo gestor) |
| Ganhos de afiliados | Amazon Associados (Diogo) | a definir a 16 nov | 20 dez | 23 nov: **0,00 €** em novembro e nos últimos 30 dias (Amazon, 0 pedidos). Aviso: falta o titular preencher as informações de pagamento. Awin fechada (só Amazon) | em risco |
| Cliques no link (bio, stories, Facebook) | Meta Business Suite (Diogo) | a definir a 16 nov | 20 dez | 23 nov: cliques em ligações **sem dados** (não aparecem na visão geral). Semana 15–21 nov: FB 6 visualizadores, IG alcance 2, 49 conteúdos (13 publicações FB, 23 histórias FB, 13 publicações IG). FB 30 dias (24 out–22 nov): 60 visualizações, 21 visualizadores, 116 visitas, 1 interação, 1 seguidor | em risco |

## 3. Alarmes (evitam perder visitas)

| Alarme | Fonte | Quando dispara | O que se faz |
| --- | --- | --- | --- |
| Limite do Brevo | `/painel` (emails por dia) | mais de 200 emails num dia, dois dias seguidos | O gestor avisa o Diogo para pagar o Brevo desse mês e prepara a subida de `DAILY_EMAILS` (testes + aprovação) |
| Página nova sem aparecer no Google | Search Console | 14 dias depois de publicada sem impressões | O `seo` revê a página e o Diogo volta a pedir a indexação |
| Pouco clique no Google | Search Console | página com muitas impressões e menos de 1 % de cliques | O `seo` reescreve título e descrição |

## Como se garante que se cumpre

1. **À segunda-feira** o Diogo envia (pode ser uma fotografia do ecrã): Search Console dos últimos 7 dias (cliques, impressões, pesquisas e páginas), `/painel` (sorteios e emails por dia), Amazon Associados (cliques e ganhos da semana) e Meta (alcance e cliques no link).
2. O gestor atualiza as tabelas acima e marca o estado de cada KPI.
3. Cada KPI **em risco** ou **falhou** recebe uma ação concreta no `gestao/tarefas.md`, com dono e data.
4. **16 nov:** com duas semanas de dados, o gestor põe número nas metas «a definir» e confirma ou corrige as estimativas.
5. O resumo ao Diogo diz sempre: o que está em linha, o que está em risco e o que se vai fazer.

## Medições reais (lidas pela rotina das 10:40, passadas ao gestor a 6 nov)

Só números lidos nas fontes, com a data em que foram lidos. As tabelas acima ficam para o gestor marcar estados à segunda.

| Indicador | Valor | Período | Fonte | Lido a |
| --- | --- | --- | --- | --- |
| Cliques do Google | 20 | 28 out a 3 nov | Search Console | 5 e 6 nov (não mudou) |
| Impressões | 492 | 28 out a 3 nov | Search Console | 5 e 6 nov |
| CTR média | 4,1 % | 28 out a 3 nov | Search Console | 5 e 6 nov |
| Posição média | 12,7 | 28 out a 3 nov | Search Console | 5 e 6 nov |
| Pesquisa com mais cliques | «prendas engraçadas para amigo secreto até 5€»: 4 cliques, 49 impressões, posição 8,5 | 28 out a 3 nov | Search Console | 5 nov |
| Páginas com mais impressões | /regras-do-amigo-secreto/ 87 (posição 6,4; CTR 1,1 %), /prendas-engracadas-amigo-secreto/ 85, /ideias-de-prendas-amigo-secreto/ 72 (posição 39,1) | 28 out a 3 nov | Search Console | 5 nov |
| Sorteios criados (total) | 10 | até 5 nov | `/painel` | 5 nov, 10:50 |
| Convites enviados (total) | 51 | até 5 nov | `/painel` | 5 nov |
| Pessoas que já sortearam | 37 (73 %) | até 5 nov | `/painel` | 5 nov |
| Pessoas por sorteio | 5,1 | até 5 nov | `/painel` | 5 nov |
| Sorteios por dia | 30 out: 3 · 31 out: 1 · 2 nov: 3 · 3 nov: 1 · 4 nov: 1 · 5 nov (até 10:50): 1 | 30 out a 5 nov | `/painel` | 5 nov |
| Sorteio de teste | +1 sorteio e 3 convites («Teste spam 6 nov», emails sapatinhonatal+spam1/2/3); descontar | 6 nov, 15:07 | criado pela rotina | 6 nov |
| Cliques na Amazon | 2 | novembro até 6 nov | Amazon Afiliados | 6 nov |
| Ganhos da Amazon | 0,00 € (0 pedidos) | novembro até 6 nov | Amazon Afiliados | 6 nov |
| Seguidores Facebook | 1 | 6 nov | Meta Business Suite | 6 nov |
| Seguidores Instagram | 1 | 6 nov | Meta Business Suite | 6 nov |
| Facebook: visualizações / visualizadores / interações / cliques em ligações / visitas | 37 / 9 / 0 / 0 / 63 | 29 out a 4 nov | Meta Business Suite | 5 nov |
| Instagram: visualizações / visualizadores / interações | 40 / 2 / 2 | 29 out a 4 nov | Meta Business Suite | 5 nov |
| Emails de backlinks | 22 enviados, 7 lembretes, 5 agendados, 0 respostas, 0 links | 30 out a 6 nov | Gmail sapatinhonatal | 6 nov |
| Backlinks publicados | 1 (TechBit, artigo de 9 nov, 4 links sem nofollow) | até 11 nov | Gmail sapatinhonatal + página do artigo | 11 nov, 19:50 |
| Awin | 9 lojas pendentes, 0 aprovadas, 0 recusadas | pedidos de 31 out | Awin | 5 nov |
| Teste de entrega dos convites | 3 de 3 na Caixa principal, 0 no Spam | 6 nov | Gmail sapatinhonatal | 6 nov |
| Cliques / impressões / CTR / posição (Google) | 25 / 612 / 4,1 % / 12 | 29 out a 4 nov | Search Console | 7 nov, ~7:50 |
| Pesquisa com mais cliques | «prendas engraçadas para amigo secreto até 5€»: 4 cliques, 53 impressões | 29 out a 4 nov | Search Console | 7 nov |
| Sorteios / convites / sortearam (painel, com testes) | 13 / 60 / 39 (65 %) | até 7 nov, ~7:50 | `/painel` | 7 nov |
| Sorteios reais (sem os 3 testes de 6 nov) | total 10 sorteios, 51 convites; 31 out–6 nov: 7; 6 nov: 0; 7 nov: 0 até ~7:50 | 30 out a 7 nov | `/painel` | 7 nov |
| Cliques na Amazon | 3 em novembro (4 nos últimos 30 dias), 0 pedidos, 0,00 € | até 7 nov | Amazon Afiliados | 7 nov |
| Cliques / impressões / CTR / posição (Google) | 31 / 992 / 3,1 % / 11,7 (semana anterior 26 out–1 nov: 9 / 276 / 3,3 % / 14,1) | 2 a 8 nov | Search Console | 9 nov, ~9:10 |
| Google por página (cliques / impressões / CTR / posição) | /prendas-amigo-secreto-ate-5-euros/ 8 / 145 / 5,5 % / 8,5 · /prendas-engracadas-amigo-secreto/ 6 / 134 / 4,5 % / 9,7 · /criar 5 / 40 / 12,5 % / 11,3 · /regras-do-amigo-secreto/ 0 / 166 / 0 % / 8,3 · /ideias-de-prendas-amigo-secreto/ 0 / 134 / 0 % / 28,6 · /prendas-amigo-secreto-colegas/ 2 / 71 / 2,8 % / 8,2 · /roleta-amigo-secreto/ 0 / 66 / 0 % / 8,2 | 2 a 8 nov | Search Console | 9 nov |
| CTR e posição de 4 a 8 nov (pedido do seo) | /regras-do-amigo-secreto/ 0 cliques, 130 impressões, CTR 0 %, posição 8,6 · /prendas-engracadas-amigo-secreto/ 4 / 109 / 3,7 % / 10,1 · /ideias-de-prendas-amigo-secreto/ 0 / 111 / 0 % / 27,7. Total do site 4–8 nov: 19 / 770 / 2,5 % / 11,7 | 4 a 8 nov | Search Console | 9 nov |
| Pesquisas com mais impressões | «prendas engraçadas para amigo secreto até 5€» 4 cliques / 46 / posição 9,5 · «prendas amigo secreto» 0 / 21 / 30,6 · «ideias prendas amigo secreto» 0 / 16 / 27,8 · «ideias prenda amigo secreto» 0 / 14 / 32,6 · «roleta de amigo secreto» 0 / 9 / 8,7 · «roleta amigo secreto» 0 / 8 / 9,0 · «prendas engraçadas para amigo secreto até 10€» 1 / 5 / 13,4 | 2 a 8 nov | Search Console | 9 nov |
| Páginas do sitemap sem impressões | /prendas-ultima-hora-amigo-secreto/ (publicada 31 out; 0 impressões de 26 out a 8 nov), /troca-de-prendas-natal/ (publicada 3 nov), /guias/, /como-funciona-o-sapatinho-privacidade/ | 26 out a 8 nov | Search Console + `site/sitemap.xml` | 9 nov |
| Sorteios por dia (painel, com testes) | 30 out 3 · 31 out 1 · 2 nov 3 · 3 nov 1 · 4 nov 1 · 5 nov 1 · 6 nov 3 (todos teste) · 7 e 8 nov 0. Totais do painel: 13 sorteios / 60 convites / 39 sortearam | 30 out a 8 nov | `/painel` | 9 nov, ~9:05 |
| Sorteios reais (sem os 3 testes de 6 nov, 9 convites) | 2–8 nov: 6 sorteios, 34 convites, 27 sortearam (79 %). 30 out–1 nov: 4 / 17 / 10. Total: 10 / 51 / 37 (73 %) | 30 out a 8 nov | `/painel` | 9 nov |
| Emails por dia | o painel não mostra emails por dia; convites por dia no máximo 14 (30 out); 2–8 nov no máximo 13 (2 nov) | 30 out a 8 nov | `/painel` | 9 nov |
| Amazon | 5 cliques em novembro, 0 pedidos, 0,00 €; 6 cliques nos últimos 30 dias (10 out–8 nov). Aviso fiscal por concluir | 1 a 8 nov | Amazon Afiliados (atualizado 9 nov 02:37) | 9 nov |
| Meta | FB visualizadores 8, IG alcance 4, 45 conteúdos (13 publicações FB, 20 histórias FB, 12 publicações IG). 30 dias: FB 40 visualizações, 12 visualizadores, 97 visitas, 1 interação, 1 seguidor. Cliques em ligações: sem dados | 1 a 7 nov | Meta Business Suite | 9 nov |
| Awin | sem dados: pede login do Diogo | — | Awin | 9 nov |
| Sorteios por dia (painel) | 9 nov 2 (1 real + 1 teste) · 10 nov 2 (13 convites, 13 sortearam) · 11 nov 0 até ~9:20. Totais do painel 17 / 84 / 62 (74 %); reais 13 sorteios / 72 convites | 30 out a 11 nov | `/painel` | 11 nov, ~9:20 |
| Cliques / impressões / CTR / posição (Google) | 39 / ~1,08 mil / 3,6 % / 11,4 (2–8 nov: 31 / 992 / 3,1 % / 11,7) | 3 a 9 nov | Search Console | 11 nov, ~9:25 |
| /regras-do-amigo-secreto/ | 1 clique / 189 impressões (~0,5 %) | 3 a 9 nov | Search Console | 11 nov |
| Brevo | 80 enviados, 100 % entregues, 0 % devoluções e queixas, aberturas ~53 % | 4 a 11 nov | Brevo | 11 nov, ~9:45 |
| Awin | 8 pendentes, 0 aprovadas, Worten recusada | pedidos de 31 out | Awin | 11 nov |
| Amazon | sem dados (página de erro no Chrome) | — | Amazon Afiliados | 11 nov |
| Cliques / impressões / CTR / posição (Google) | 38 / 999 / 3,8 % / 11,4 (28 out–3 nov: 20 / 492 / 4,1 % / 12,7 → +90 % cliques) | 4 a 10 nov | Search Console | 12 nov, ~7:55 |
| Google por página (cliques / impressões / CTR / posição) | /prendas-amigo-secreto-ate-5-euros/ 9 / 147 / 6,1 % / 7,9 · /prendas-engracadas-amigo-secreto/ 6 / 134 / 4,5 % / 10,0 · /ideias-de-prendas-amigo-secreto/ 4 / 146 / 2,7 % / 26,4 · /pistas-e-mensagens-amigo-secreto/ 3 / 51 / 5,9 % / 12,6 · / 3 / 40 / 7,5 % / 8,6 · /regras-do-amigo-secreto/ 2 / 172 / 1,2 % / 8,5 · /prendas-amigo-secreto-colegas/ 2 / 72 / 2,8 % / 8,1 · /roleta-amigo-secreto/ 1 / 54 / 1,9 % / 7,1 · /prendas-amigo-secreto-homem/ 0 / 42 / 0 % / 12,7 · /prendas-amigo-secreto-ate-10-euros/ 0 / 31 / 0 % / 9,9 · /prendas-amigo-secreto-ate-15-euros/ 0 / 28 / 0 % / 7,4 · /prendas-amigo-secreto-ate-20-euros/ 0 / 19 / 0 % / 4,8 · /prendas-ultima-hora-amigo-secreto/ 0 / 1 / 0 % / 8,0 | 4 a 10 nov | Search Console | 12 nov |
| Pesquisas com mais impressões | «prendas engraçadas para amigo secreto até 5€» 2 / 29 / posição 9,0 · «prendas amigo secreto» 0 / 21 / 30,4 · «ideias prendas amigo secreto» 0 / 17 / 26,3 · «ideias prenda amigo secreto» 0 / 14 / 31,7 · «ideias originais para amigo secreto» 0 / 9 / 33,9 · «roleta de amigo secreto» 0 / 8 / 8,3 · «prendas engraçadas para amigo secreto até 10€» 1 / 8 / 13,4 · «prendas para homem até 10€» 0 / 4 / 8,5 · «ideias para amigo secreto no trabalho» 0 / 4 / 9,5 · «prendas engraçadas para colegas de trabalho» 0 / 4 / 11,3 | 4 a 10 nov | Search Console | 12 nov |
| Páginas do sitemap sem impressões | /troca-de-prendas-natal/ (publicada 3 nov; 14 dias a 17 nov), /como-funciona-o-sapatinho-privacidade/. /prendas-ultima-hora-amigo-secreto/ já teve 1 impressão | 4 a 10 nov | Search Console | 12 nov |
| Indexação | 25 indexadas, 9 não indexadas: 4 bloqueadas pelo robots.txt, 3 «página alternativa com etiqueta canónica correta», 1 redirecionamento, 1 404 (validação iniciada). As 3 canónicas são /?utm_source=techbitpt, /criar?utm_source=techbitpt e /amigo-secreto-na-empresa/?utm_source=techbitpt (rastreadas a 9 nov; vêm do artigo da TechBit; o Google usa a canónica sem `?utm`, está correto) | até 12 nov | Search Console | 12 nov |
| Sorteios por dia (painel, com testes) | 9 nov 2 / 11 convites (1 teste, 3 convites) · 10 nov 2 / 13 · 11 nov 1 / 14 · 12 nov 1 / 3 (teste do suporte «Teste entrega 12 nov»). Totais do painel 19 / 101 / 71 (70 %); reais 14 sorteios / 86 convites / 69 sortearam (80 %) | 30 out a 12 nov | `/painel` | 12 nov, ~8:00 |
| Emails por dia | o painel não mostra emails por dia; convites por dia no máximo 14 (11 nov). Sem alarme do Brevo | 30 out a 12 nov | `/painel` | 12 nov |
| Amazon | 11 cliques em novembro, 0 pedidos, 0,00 €; 12 cliques nos últimos 30 dias. Aviso: faltam as informações de pagamento do titular | 1 a 12 nov | Amazon Afiliados (atualizado 12 nov) | 12 nov |
| Awin | sem dados: pede login do Diogo | — | Awin | 12 nov |
| Meta (Facebook) | 40 visualizações, 12 visualizadores, 107 visitas, 1 seguidor; cliques em ligações: sem dados | 13 out a 11 nov | Meta Business Suite | 12 nov |
| Sorteios por dia (painel, com testes) | 9 nov 2 / 11 · 10 nov 2 / 13 · 11 nov 1 / 14 · 12 nov 1 / 3 (teste do suporte) · 13 nov 0 até ~7:50. Totais do painel 19 / 101 / 72 (71 %); reais 14 sorteios / 86 convites / 69–70 sortearam (80–81 %). Semana 9–15 nov: 4 reais até agora (2–8 nov: 6) | 30 out a 13 nov | `/painel` | 13 nov, ~7:50 |
| Cliques / impressões / CTR / posição (Google) | sem atualização: 38 / 999 / 3,8 % / 11,4 (igual à leitura de 12 nov) | 4 a 10 nov (provável) | Search Console | 13 nov, ~8:05 |
| Amazon | 9 cliques, 0 pedidos, 0,00 € (6–12 nov); 12 cliques em 30 dias → 3 de 14 out a 5 nov. Filtro por código devolve 0 em todos: sem dados por código | 6 a 12 nov | Amazon Afiliados (atualizado 13 nov 03:19 CET) | 13 nov |
| Visitas ao site | 209 visitas, 244 páginas vistas. Referenciadores: direto 146, google 29, m.facebook 14, facebook 9, techbit.pt 5, mail.google.com 3, app Gmail 2, l.instagram 1. Caminhos: /r 67, / ~60, até 5 € 12, engraçadas 9, /criar 9, /painel/ 8, homem 7 | 7 dias até 13 nov | Cloudflare Web Analytics | 13 nov |
| Ideias de 6/9 nov (utm sorteio / calendario; prendas no resultado) | sem dados: não há medição de utm (painel sem origens; Cloudflare guarda caminhos sem query); o /r não tem links da Amazon | 6 a 13 nov | `/painel` + Cloudflare + Amazon | 13 nov |
| Brevo | 85 enviados, 100 % entregues, 0 % rejeitados/queixas, aberturas ~60 % | 6 a 13 nov | Brevo | 13 nov |
| Awin | sem dados: não aberto (a 12 nov pedia login) | — | Awin | 13 nov |
| Sorteios por dia (painel, com testes) | 9 nov 2 / 11 (1 teste) · 10 nov 2 / 13 · 11 nov 1 / 14 · 12 nov 1 / 3 (teste) · 13 nov 0 · 14 nov 1 / 3 (não marcado como teste) · 15 nov 0 · 16 nov 0 até ~10:00. Sortearam por dia: 14 nov 10, 15 nov 1, 16 nov 1. Totais 20 / 104 / 85 (82 %). Semana 9–15 nov: 5 reais (2–8 nov: 6). Antes das experiências (9–13 nov): 4 reais em 5 dias (0,8/dia); depois (14 nov–16 nov ~10:00): 1 em ~2,4 dias | 30 out a 16 nov | `/painel` | 16 nov, ~10:00 |
| Limite e tamanho (painel, total) | limite: até 5 € 1, até 10 € 12, até 15 € 1, até 20 € 1, sem limite 5; grupos: 3–5 12, 6–10 7, 11–20 1; 1 de 20 com exclusões | até 16 nov | `/painel` | 16 nov |
| Emails por dia | o painel não mostra emails por dia; convites por dia no máximo 14 (11 nov). Sem alarme do Brevo | 9 a 16 nov | `/painel` | 16 nov |
| Visitas ao site | 11 visitas, 13 páginas vistas nas últimas 24 h (−61 % face às 24 h anteriores, segundo a Cloudflare). As `/ir/` contam: aparecem /ir/prendas/ultima-hora/ e /ir/prendas/ideias/ (1 medição cada nas 24 h). Contagem por caminho desde 14 nov: sem dados (o Chrome deixou de responder a meio da leitura) | 15–16 nov | Cloudflare Web Analytics | 16 nov, ~10:05 |
| Search Console, Amazon (por código), Awin, Meta | sem dados: o Chrome ficou bloqueado (outro separador do grupo abriu um site bloqueado pela extensão e todas as ações falharam a partir de ~10:10) | 9 a 15 nov | — | 16 nov |
| Sorteios por dia (painel, com testes) | 17 nov **1 / 9 convites** (21 sortearam nesse dia) · 18 nov 0 até ~7:55 (sem linha). Totais do painel **23 sorteios / 154 convites / 144 sortearam (94 %)**, 6,7 pessoas por sorteio (17 nov ~8:00: 22 / 145 / 85 %) | 17 a 18 nov | `/painel` | 18 nov, ~7:55 |
| Emails por dia | o painel não mostra emails por dia; convites por dia: 41 a 16 nov, 9 a 17 nov. Sem alarme do Brevo | 16 a 18 nov | `/painel` | 18 nov |
| Visitas ao site | 200 visitas, 219 páginas vistas (últimos 3 dias, ~15 nov 8:00 a 18 nov 8:00; +25 % visitas). Caminhos: /r 107 (só até 17 nov; já não aparece nas últimas 24 h), /org 52, / 15, /ideias-de-prendas 8, /criar 8, /ir/prendas/ideias/ 5, /prendas-ultima-hora 5, /links/ 2. Últimas 24 h: 15 visitas, 18 páginas vistas (/ 4, /org 3) | 15 a 18 nov | Cloudflare Web Analytics | 18 nov, ~8:00 |
| Experiências `/ir/` (páginas vistas, 7 dias) | /ir/org/ **0** (/org 52 em 3 dias) · /ir/redes/ **0** · /ir/redes-prendas/ **0** · /ir/lembrete/ **0** · /ir/sorteio/ **0** · /links/ 4 | 11 a 18 nov | Cloudflare Web Analytics (filtro por caminho) | 18 nov, ~8:05 |
| Cliques / impressões por dia (Google) | 10 nov 4 / 28 · 11 nov 0 / 0 · 12 nov 0 / 0 · 13 nov 0 / 3 · 14 nov 0 / 1 · 15 nov 0 / 0 · 16 nov 0 / 3 · 17 nov 0 / 0. Total 4 / 35, CTR 11,4 %, posição 13,8. Sem sinal de recuperação | 10 a 17 nov | Search Console | 18 nov, ~8:10 |
| Amazon | **14 cliques em novembro**, 0 produtos pedidos, 0,00 €; 15 cliques nos últimos 30 dias, 0,00 € de comissões | 1 a 18 nov | Amazon Afiliados (atualizado 18 nov) | 18 nov |
| Sorteios por dia (painel, com testes) | 18 nov 0 / 0 (1 sorteou) · 19 nov **1 / 3** até ~8:00 (teste do suporte «Teste entrega 19 nov»; descontar). Totais do painel **24 / 157 / 146 (93 %)**, 6,5 pessoas por sorteio; sem testes de hoje 23 / 154. Semana 16–22 nov: 3 reais | 18 a 19 nov | `/painel` | 19 nov, ~7:55–8:15 |
| Emails por dia | o painel não mostra emails por dia; convites por dia: 0 a 18 nov, 3 a 19 nov (teste). Sem alarme do Brevo | 18 a 19 nov | `/painel` | 19 nov |
| Visitas ao site | **371 visitas, 401 páginas vistas** (sem bots). Referenciadores (páginas vistas): direto 324, sapatinho-natal.pt 30, www.facebook.com 17, app Gmail 15, m.facebook.com 8, www.google.com 2, techbit.pt 2, mail.google.com 1, www.ecosia.org 1, securelinks.cloud-security.net 1. **Bing, DuckDuckGo, ChatGPT: 0** (não aparecem). Caminhos: /r 128, /org 52, / 46, /criar 23, /ideias-de-prendas 16, /prendas-ultima-hora 10, /guias/ 8. Países: Portugal 217, Alemanha 108, Brasil 41, EUA 25 | 12 a 19 nov (últimos 7 dias) | Cloudflare Web Analytics | 19 nov, ~8:05 |
| Experiências `/ir/` (páginas vistas, 7 dias, filtro «path começa por /ir/») | total 9: /ir/prendas/ideias/ 5, /ir/prendas/ultima-hora/ 2, /ir/prendas/ate-5/ 1, /ir/prendas/ate-10/ 1. **/ir/redes/ 0 · /ir/redes-prendas/ 0 · /ir/lembrete/ 0 · /ir/sorteio/ 0** (logo 0 desde 17 nov) | 12 a 19 nov | Cloudflare Web Analytics | 19 nov, ~8:10 |
| Cliques / impressões por dia (Google) | 10 nov 4 / 28 · 11 nov 0 / 0 · 12 nov 0 / 0 · 13 nov 0 / 3 · 14 nov 0 / 1 · 15 nov 0 / 0 · 16 nov 0 / 3 · 17 nov 0 / 0 (18 nov ainda sem dados). Últimos 7 dias com dados (11–17 nov): 0 / 7. 28 dias: 59 / 1,5 mil / 3,9 % / 12,1. Sem recuperação | 25 out a 17 nov | Search Console | 19 nov, ~8:00 |
| Amazon | **15 cliques em novembro**, 0 pedidos, 0,00 €; 16 cliques e 0,00 € nos últimos 30 dias (20 out–18 nov). Por código: sem dados | 1 a 18 nov | Amazon Afiliados (atualizado 19 nov 02:42 CET) | 19 nov |
| Bing Webmaster Tools | abre sem login; páginas indexadas: sem dados («os dados estão a ser processados, até 48 h») | site ligado a 18 nov | Bing Webmaster Tools | 19 nov |
| Sorteios por dia | 19 nov: 1 (teste do `suporte`) · 20 nov: 0 | 19–20 nov | `/painel` | 21 nov, 7:46 |
| Painel (total) | 24 sorteios / 157 convites / 148 sortearam (94 %), 6,5 pessoas por sorteio | até 20 nov | `/painel` | 21 nov, 7:46 |
| Google (7 dias) | 0 cliques / 9 impressões / posição 43,3 | 13 a 19 nov | Search Console | 21 nov, 7:47 |
| Páginas indexadas (Google) | 25 indexadas, 9 não indexadas (robots 4, canónica 3, redirecionamento 1, 404 1: todas de propósito ou já tratadas) | 21 nov | Search Console | 21 nov |
| Cliques / impressões / CTR / posição (Google) | 0 / 7 / 0 % / 58,3 (por dia 15–21 nov: 0/0, 0/3, 0/0, 0/2, 0/0, 0/1, 0/1). Páginas: /regras-do-amigo-secreto/ 4 impressões, / 2, e 1 cada: /privacidade/, /roleta-amigo-secreto/, /amigo-secreto-criancas/, homem, mulher, colegas, /criar, /amigo-secreto-black-friday/ | 15 a 21 nov | Search Console | 23 nov, ~8:00 |
| Cliques / impressões / CTR / posição (Google) | 59 / 1,51 mil / 3,9 % / 12,2 | 25 out a 21 nov (28 dias) | Search Console | 23 nov |
| Brevo (emails enviados por dia) | 16 nov 81 · 17 nov 31 · 18 nov 1 · 19 nov 5 · 20 nov 1 · 21 nov 51 · **22 nov 218 (207 entregues)** · 23 nov 4 até ~8:00. Semana: 392 enviados, 96,94 % entregues, rejeitados 2,3 %, hard bounce 0,77 %, bloqueados 0,77 %, queixas 0 %, aberturas estimadas 69 % (22 nov: 141) | 16 a 23 nov | Brevo (estatísticas transacionais) | 23 nov, ~8:05 |
| Amazon | **21 cliques em novembro**, 0 pedidos, 0,00 €; 22 cliques e 0,00 € nos últimos 30 dias | 1 a 22 nov | Amazon Afiliados (atualizado 23 nov) | 23 nov |
| Meta | semana 15–21 nov: FB 6 visualizadores, IG alcance 2, 49 conteúdos. 30 dias (24 out–22 nov) FB: 60 visualizações, 21 visualizadores, 116 visitas, 1 interação, 1 seguidor. Cliques em ligações: sem dados | 15 a 22 nov | Meta Business Suite | 23 nov |
| Visitas ao site (origem do pico de 22 nov) | sem dados: precisa de login do Diogo (a Cloudflare pediu início de sessão) | 22 nov | Cloudflare Web Analytics | 23 nov |
| Cliques / impressões / CTR / posição (Google) | 0 / 7 / 0 % / 58,3 (por dia 15–21 nov: 0/0, 0/3, 0/0, 0/2, 0/0, 0/1, 0/1). Páginas: /regras-do-amigo-secreto/ 4 impressões, / 2, e 1 cada: /privacidade/, /roleta-amigo-secreto/, /amigo-secreto-criancas/, homem, mulher, colegas, /criar, /amigo-secreto-black-friday/ | 15 a 21 nov | Search Console | 23 nov, ~8:00 |
| Cliques / impressões / CTR / posição (Google) | 59 / 1,51 mil / 3,9 % / 12,2 | 25 out a 21 nov (28 dias) | Search Console | 23 nov |
| Brevo (emails enviados por dia) | 16 nov 81 · 17 nov 31 · 18 nov 1 · 19 nov 5 · 20 nov 1 · 21 nov 51 · **22 nov 218 (207 entregues)** · 23 nov 4 até ~8:00. Semana: 392 enviados, 96,94 % entregues, rejeitados 2,3 %, hard bounce 0,77 %, bloqueados 0,77 %, queixas 0 %, aberturas estimadas 69 % (22 nov: 141) | 16 a 23 nov | Brevo (estatísticas transacionais) | 23 nov, ~8:05 |
| Amazon | **21 cliques em novembro**, 0 pedidos, 0,00 €; 22 cliques e 0,00 € nos últimos 30 dias | 1 a 22 nov | Amazon Afiliados (atualizado 23 nov) | 23 nov |
| Meta | semana 15–21 nov: FB 6 visualizadores, IG alcance 2, 49 conteúdos. 30 dias (24 out–22 nov) FB: 60 visualizações, 21 visualizadores, 116 visitas, 1 interação, 1 seguidor. Cliques em ligações: sem dados | 15 a 22 nov | Meta Business Suite | 23 nov |
| Visitas ao site (origem do pico de 22 nov) | sem dados: precisa de login do Diogo (a Cloudflare pediu início de sessão) | 22 nov | Cloudflare Web Analytics | 23 nov |

## 3 dez 2026 (quinta, KPIs completos)

Lido pelo `analista` a 3 dez, ~7:50–8:20 (Lisboa). Painel lido pelo gestor às 7:46. Search Console com dados até 1 dez. Amazon atualizado a 3 dez às 02:33 CET. Cloudflare em dias UTC, sem bots, páginas vistas (amostragem adaptativa), via GraphQL da sessão do painel. Awin: sem dados (pede login). Brevo e Meta não lidos neste turno.

### Os 5 números do gestor (semana a semana)

| Número | Esta semana | Semana anterior | Variação | Fonte e hora |
| --- | --- | --- | --- | --- |
| Sorteios por semana | **30 nov–6 dez: 46 até agora** (30 nov 14 · 1 dez 11 · 2 dez 21 · 3 dez 0 até 7:46) | 23–29 nov: 89 (mesmos 3 dias, 23–25 nov: 38) | **+21 %** nos mesmos dias | `/painel` (gestor), 7:46 |
| Receita de afiliados por semana | 26 nov–2 dez: **0,28 €** de ganhos (1 pedido de 6,99 € a 30 nov, enviado a 1 dez); 41 cliques | 19–25 nov: 0,00 € (44 cliques) | +0,28 € (base zero); cliques −7 % | Amazon Afiliados (3 dez 02:33 CET) |
| Cliques do Google por semana | 25 nov–1 dez: **18 cliques / 45 impressões / CTR 40 % / posição 26,8** | 18–24 nov: 7 / 18 / 38,9 % / 49,8 | **+157 %** (base pequena) | Search Console (comparação «7 dias anteriores») |
| Backlinks publicados | sem dados (último conhecido: 1, TechBit) | 1 | sem dados | não lido |
| Sortearam ÷ convites | semana 30 nov–2 dez: **81 %** (398 de 490); total **78 %** (1 263 de 1 609) | 23–29 nov: 81 %; total a 2 dez 77 % | igual na semana; total +1 ponto | `/painel` (gestor) |

### Leituras

| Indicador | Valor | Período | Fonte |
| --- | --- | --- | --- |
| Painel | 2 dez fechou com **21 sorteios / 243 convites / 201 sortearam** (máximo de convites e de sortearam num dia); 3 dez 0 / 0 / 14 até 7:46; total 183 / 1 609 / 1 263 (78 %) | até 3 dez, 7:46 | `/painel` (gestor) |
| Google por dia (cliques / impressões) | 25 nov 5/8 · 26 1/3 · 27 1/4 · 28 3/11 · 29 6/11 · 30 2/7 · **1 dez 0/1** | 25 nov–1 dez | Search Console |
| Google, páginas | / 17 / 33 / pos. 8,6 · /privacidade/ 1 / 1 / 10 · /regras-do-amigo-secreto/ 0 / 9 / 98,4 · /criar 0 / 4 / 3,2 · /amigo-secreto-na-empresa/ 0 / 1 / 3 · /prendas-amigo-secreto-ate-5-euros/ 0 / 1 / 25 | 25 nov–1 dez | Search Console |
| Google, pesquisas | «amigo secreto» 0 / 9 (semana anterior 8) · «prendas até 5 euros» 0 / 1 · «sorteio amigo secreto email» 0 / 1 · «sorteio amigo secreto» 0 / 1 (as dos 18 cliques estão ocultas pelo Google) | 25 nov–1 dez | Search Console |
| Páginas de notoriedade | **Google: 0 impressões** em /amigo-secreto-solidario/, /cartoes-etiquetas-amigo-secreto-imprimir/ e /origem-do-amigo-secreto/ (não aparecem na lista de páginas). Estado de indexação: sem dados (a inspeção de URL não abriu por link direto). Cloudflare: solidário 30 nov 1 · 2 dez 2; cartões 2 dez 3; origem 2 dez 1 | 25 nov–2 dez | Search Console + Cloudflare |
| Amazon dezembro | 1–2 dez: **25 cliques**, 0 pedidos, 1 produto enviado (6,99 €), **0,28 €** de ganhos | 1–2 dez | Amazon Afiliados |
| Amazon por dia (cliques) | 24 nov 8 · 25 27 · 26 3 · 27 7 · 28 3 · 29 0 · 30 3 (1 pedido) · 1 dez 2 · **2 dez 23** | 24 nov–2 dez | Amazon Afiliados |
| Amazon 30 dias e por código | 3 nov–2 dez: 98 cliques, 1 pedido, conversão 1,02 %, ganhos 0,28 €. Por «Número de referência»: **«Other» 52 cliques** / 1 pedido (a 2 dez: 31) · sapatinhonata-21 46 / 0 (a 2 dez: 46) → os cliques novos de 2 dez são quase todos «Other» (/r ou redes, que não se separam) | 3 nov–2 dez | Amazon Afiliados |
| Visitas ao site | 30 nov **311 pv / 245 visitas** · 1 dez 178 / 138 · **2 dez 338 / 242** · 3 dez 23 / 20 até ~8:00; 30 nov–2 dez: 827 pv / 625 visitas | dias UTC | Cloudflare Web Analytics |
| Início → /criar (pv /criar ÷ pv /) | 30 nov 58 % (72 ÷ 124) · 1 dez 191 % (61 ÷ 32) · 2 dez 60 % (62 ÷ 103); 3 dias 75 % (195 ÷ 259) | 30 nov–2 dez | Cloudflare |
| /org | 30 nov 6 · 1 dez 5 · 2 dez 16 · 3 dez 2 | 30 nov–3 dez | Cloudflare |
| `/ir/` das experiências de 30 nov (para os fechos de 4 dez) | **/ir/r/etiquetas/ 0 · /ir/r/pistas/ 0** · /ir/nao-recebi/ 1 (30 nov) · /ir/grupo/ 30 nov 11, 1 dez 3, 2 dez 7 · /ir/prendas/ultima-hora/ 2 · 4 · 2 · **/ir/amazon/prazo/*: 2** (2 dez: prazo/ate-15 1, prazo/ate-5 1) · /ir/amazon/ate-*: 3 (ate-30/perfumes 1 a 30 nov, ate-10/velas 2 a 2 dez) · /ir/amazon/livre/ate-50/ 2 (1 dez) · /ir/org-lembrete/ 1 (2 dez). Acima de 20 € (ate-30 + livre/ate-50): 3 | 30 nov–2 dez (3 dez sem nenhuma destas até ~8:00) | Cloudflare |
| Outras `/ir/` | /ir/guia/ 3 · 19 · 4 · /ir/prendas/ate-15/ 1 · 0 · **12** · /ir/prendas/ideias/ 7 · 3 · 8 · /ir/prendas/ate-10/ 7 · 4 · 2 · /ir/prendas/engracadas/ 0 · 2 · 6 · /ir/email-prendas/ate-5/ 0 · 1 · 6 · /ir/email-prendas/ate-15/ 2 dez 3 · /ir/email/ 1 dez 1 (30 nov · 1 dez · 2 dez) | 30 nov–2 dez | Cloudflare |
| Páginas mais vistas 2 dez | / 103 · /criar 62 · **/prendas-amigo-secreto-ate-5-euros/ 24** (1 dez 4) · **/prendas-amigo-secreto-ate-15-euros/ 20** · /org 16 · ideias 15 · engraçadas 14 | 2 dez | Cloudflare |
| Origem 2 dez (páginas vistas) | direto 224, sapatinho-natal.pt 96, **google 7**, bing 5, app Gmail 3, facebook.com 2, yahoo 1 (1 dez: google 0) | 2 dez | Cloudflare |

### O que mudou

- Subiu: 2 dez foi o melhor dia em convites (243) e sortearam (201); visitas 338 pv (o dobro de 1 dez). Amazon 23 cliques a 2 dez, quase todos com código «Other». Google 25 nov–1 dez 18 cliques (+157 %), e a Cloudflare voltou a ver 7 visitas do Google a 2 dez.
- Desceu: Google a 1 dez só 1 impressão e 0 cliques (os 18 cliques são de 25–30 nov). Receita: só os 0,28 € do pedido de 30 nov; 0 pedidos em dezembro.
- Experiências de 30 nov (prazo, Amazon acima de 20 €, etiquetas e pistas no /r, «não recebi»): em 3 dias, etiquetas 0, pistas 0, prazo 2, acima de 20 € 3, «não recebi» 1. Os 23 cliques da Amazon a 2 dez não batem com as 4 vistas de /ir/amazon/* nesse dia: vieram de outro lado (hipótese: redes ou links diretos; não se separa porque os códigos não estão registados).

### Alarmes

- **Segundos emails perto do modo 1 email:** 2 dez 201 sortearam (≈ segundos emails, estimativa) contra 240 do modo 1 email (84 %) e 300 do teto. Se o pico continuar, um dia de 25+ sorteios liga o modo 1 email. Brevo 2 dez ≈ 444 emails (243 convites + ~201, estimativa; não lido); 30 nov ≈ 270, 1 dez ≈ 174 → se 3 dez passar 200, são dois dias seguidos acima de 200.
- Google: páginas de notoriedade com 0 impressões (publicadas 29 nov–2 dez); páginas de prendas quase a 0 (só até 5 € com 1 impressão); «amigo secreto» posição ~98.
- /ir/r/etiquetas/ e /ir/r/pistas/ a 0 em 3 dias de pico.
- Queda de >30 % nos cliques: não (sobe +157 %).

## 2 dez 2026 (quarta) · leitura rápida + medições do dia

Lido pelo `analista` a 2 dez, ~8:00–8:20 (Lisboa). Painel lido pelo gestor às 7:55. Amazon atualizado a 2 dez às 02:35 CET. Search Console com dados até 30 nov. Cloudflare em dias UTC, sem bots, páginas vistas (amostragem adaptativa).

### Números

| Indicador | Valor | Período | Fonte |
| --- | --- | --- | --- |
| Painel | 1 dez 11 sorteios / 90 convites / 84 sortearam; 30 nov 14 / 157 / 113; total 162 / 1 366 / 1 052 (77 %); semana 30 nov–6 dez 25 até agora (23–29 nov: 89) | até 2 dez, 7:55 | `/painel` (gestor) |
| **Amazon: 1.º pedido** | **30 nov: 1 produto pedido, 6,99 €** (3 cliques nesse dia); enviado a 1 dez → **ganhos 0,28 €** (comissão 4,01 %). É um produto **indireto** (compraram outra coisa, não o produto da ligação) | 30 nov–1 dez | Amazon Afiliados |
| Amazon 1 dez / dezembro | 1 dez: 2 cliques, 0 pedidos, 1 enviado (6,99 €, 0,28 €). Dezembro até agora = só 1 dez | 1 dez | Amazon Afiliados |
| Amazon novembro | 75 cliques (2–30 nov), 1 pedido, 6,99 € de vendas; 30 dias (2 nov–1 dez) 77 cliques, 1 pedido, conversão 1,30 %, ganhos 0,28 € | 2 nov–1 dez | Amazon Afiliados |
| Amazon por código | **Lê-se agrupando por «Número de referência»:** sapatinhonata-21 46 cliques, 0 pedidos · **«Other» 31 cliques, 1 pedido (o de 6,99 €)**. A conta só tem o código sapatinhonata-21 registado (é o único nas listas), por isso `sapatinhores-21` (/r) e `sapatinhoredes-21` (redes) aparecem juntos como «Other» e não se separam | 2 nov–1 dez | Amazon Afiliados |
| Visitas ao site | 1 dez **178 páginas vistas / 138 visitas**; 30 nov 311 / 245; 2 dez 19 / 15 até ~8:10 | dias UTC | Cloudflare Web Analytics |
| Início → /criar | 1 dez: / 32, /criar 61 (o /criar teve mais vistas do que o início: muita gente entra direto no /criar); 30 nov: / 124, /criar 72 (58 %) | 30 nov–1 dez | Cloudflare |
| Origem 1 dez (páginas vistas) | direto 128, sapatinho-natal.pt 40, facebook.com 4, app Gmail 4, bing 2; **google 0** | 1 dez | Cloudflare |
| `/ir/` pedidas | /ir/amazon/prazo/* **0** · /ir/amazon/ate-*/ **1** (ate-30/perfumes, 30 nov) · /ir/amazon/livre/* **2** (livre/ate-50, 1 dez) · /ir/r/etiquetas/ **0** · /ir/r/pistas/ **0** · /ir/nao-recebi/ **1** (30 nov) · /ir/grupo/ 30 nov 11, 1 dez 3, 2 dez 4 · /ir/mais-30/ **0** · /ir/apoio/* **0** | 30 nov–2 dez | Cloudflare |
| Outras `/ir/` | **/ir/guia/ 1 dez 19** (30 nov 3) · /ir/prendas/ate-10/ 7 + 4 · /ir/prendas/ideias/ 7 + 3 · /ir/prendas/ultima-hora/ 2 + 4 · /ir/email-prendas/* 2 + 2 · /ir/email/ 0 + 1 (30 nov + 1 dez) | 30 nov–1 dez | Cloudflare |
| Páginas medidas (site) | /prendas-amigo-secreto-ate-5-euros/ 30 nov 2, 1 dez 4 · /amigo-secreto-solidario/ 30 nov 1, 1 dez 0 · /cartoes-etiquetas-amigo-secreto-imprimir/ 0 · /r 0 | 30 nov–1 dez | Cloudflare |
| Google 7 dias | **23 cliques / 53 impressões / CTR 43,4 % / posição 28,7**; por dia 24 nov 5/9 · 25 5/8 · 26 1/3 · 27 1/4 · 28 3/11 · 29 6/11 · 30 2/7 | 24–30 nov | Search Console |
| Google, páginas | / 22 / 38 / pos. 7,9 · /privacidade/ 1 / 1 · /regras-do-amigo-secreto/ 0 / 12 / 98,8 · /criar 0 / 4 / 3,2 · /amigo-secreto-na-empresa/ 0 / 1 · **/prendas-amigo-secreto-ate-5-euros/ 0 / 1 / pos. 25** (melhorada a 26 nov; era 0) · /amigo-secreto-solidario/ e /cartoes-etiquetas-…/ **0 impressões** (novas, 29–30 nov) | 24–30 nov | Search Console |
| Google, pesquisas | «amigo secreto» 0 / 12 / **pos. 98,8** · «amigo secreto online»: sem dados (não aparece) · «prendas até 5 euros» 0 / 1 / 25 · «sorteio amigo secreto» 0 / 1 / 66 · «sorteio amigo secreto email» 0 / 1 / 60 | 24–30 nov | Search Console |
| Buy Me a Coffee | a página pública continua só com «Follow» (sem botão do café); «Recent supporters» vazio. Contributos: sem dados (no Chrome a sessão do BMC não está aberta, aparece «Login») | 2 dez | buymeacoffee.com/sapatinho |

### O que mudou

- Subiu: Google 23 cliques / 53 impressões (22–28 nov: 17 / 40), quase tudo na página inicial (posição 7,9). Amazon com o **1.º pedido** (0,28 € de ganhos).
- Desceu: visitas 1 dez 178 pv contra 311 a 30 nov; Amazon só 2–3 cliques por dia desde 26 nov.
- Prendas da Amazon no /r (tarefa de hoje): os códigos do /r e das redes juntos tiveram 31 cliques em 30 dias e o único pedido; as /ir/amazon/* do /r tiveram 3 vistas em 30 nov–1 dez e as /ir/amazon/prazo/* 0.

### Alarmes

- Google sem recuperação nas páginas de prendas (só até 5 € com 1 impressão; restantes a 0 há ~3 semanas); «amigo secreto» na posição ~99; Google trouxe 0 visitas a 1 dez na Cloudflare.
- Amazon: códigos `sapatinhores-21` e `sapatinhoredes-21` não estão registados na conta (aparecem como «Other») → o /r e as redes não se medem em separado.
- Buy Me a Coffee: botão do café ainda não aparece (desde a criação).
- /ir/r/etiquetas/, /ir/r/pistas/, /ir/mais-30/, /ir/apoio/* a 0 desde a publicação de 30 nov.

## 30 nov 2026 (segunda) · KPIs completos

Lido pelo `analista` a 30 nov de manhã (Lisboa). Painel lido pelo gestor às 7:50. Search Console com dados até 28 nov. Amazon atualizado a 30 nov às 02:45 CET. Cloudflare em dias WET, sem bots.

### Os 5 números do gestor (semana a semana)

| Número | Esta semana | Semana anterior | Variação | Fonte e hora |
| --- | --- | --- | --- | --- |
| Sorteios por semana | **23–29 nov: 89** (por dia 11 · 11 · 16 · 13 · 14 · 8 · 16; inclui poucos de teste) | 16–22 nov: 27 (28 no painel) | **+230 %** | `/painel` (gestor), 7:50 |
| Receita de afiliados por semana | 23–29 nov: **0,00 €** (51 cliques, 0 pedidos) | 16–22 nov: 0,00 € (7 cliques) | igual (cliques ×7) | Amazon Afiliados (30 nov 02:45 CET) |
| Cliques do Google por semana | 22–28 nov: **17 cliques / 40 impressões** (16 na página inicial) | 15–21 nov: 0 / 7 | +17 (base zero) | Search Console |
| Backlinks publicados | **1** (TechBit) | 1 | igual | sem fonte nova |
| Sortearam ÷ convites | semana 23–29 nov: **81 %** (624 de 772); total 76 % (854 de 1 119) | 16–22 nov: ~60 % (145 de 243, com testes) | +21 pontos | `/painel` (diferença dos totais) |

### Leituras

| Indicador | Valor | Período | Fonte |
| --- | --- | --- | --- |
| Painel (total) | 137 sorteios / 1 119 convites / 854 sortearam (76 %); 29 nov 16 / 140 / 127 | até 30 nov, 7:50 | `/painel` |
| Google 7 dias | 17 cliques / 40 impressões / CTR 42,5 % / posição 34,5; por dia 22 nov 0/1 · 23 2/4 · 24 5/9 · 25 5/8 · 26 1/3 · 27 1/4 · 28 3/11 | 22–28 nov | Search Console |
| Google, páginas | / 16 / 27 · /privacidade/ 1 / 1 · /regras-do-amigo-secreto/ 0 / 12 · /criar 0 / 3; nenhuma página de prendas com impressões | 22–28 nov | Search Console |
| Google 28 dias | 69 cliques / 1,38 mil impressões / CTR 5 % / posição 12,6; «prendas engraçadas para amigo secreto até 5€» 5 / 66 | 1–28 nov | Search Console |
| Amazon | novembro (1–29): **72 cliques**, 0 pedidos, 0,00 €; por dia 23 nov 3 · 24 8 · 25 27 · 26 3 · 27 7 · 28 3; por código: sem dados (só aparece sapatinhonata-21) | 1–29 nov | Amazon Afiliados |
| Visitas ao site | **23–29 nov: 845 visitas / 1,17 mil páginas vistas**; 16–22 nov: 390 / 530 (amostragem) → ~+117 % | 2 semanas | Cloudflare Web Analytics |
| Origem (páginas vistas) | direto 763, sapatinho-natal.pt 329, google 26, m.facebook 16, app Gmail 15, facebook.com 14, bing 6 | 23–29 nov | Cloudflare |
| Início → /criar | **55 %** (/criar 226 ÷ / 413) | 23–29 nov | Cloudflare |
| Páginas mais vistas | / 413 · /criar 226 · /ideias-de-prendas-amigo-secreto/ 74 · /org 54 · /prendas-engracadas-amigo-secreto/ 40 · até 10 € 32 · até 5 € 31 | 23–29 nov | Cloudflare |
| `/ir/*` 26–29 nov | 74 vistas: /ir/prendas/* 44 (ideias 18, até 5 € 8, última hora 7, até 20 € 5, engraçadas 4, até 10 € 2) · /ir/grupo/ 15 · /ir/email-prendas/* 7 · /ir/guia/ 4 · /ir/email/ 1 · /ir/amazon/bf/ 1 (provável teste) · /ir/sorteio/ 1 · /ir/mais-30/ 0 ou 1 | 26–29 nov | Cloudflare |
| Brevo | **23–29 nov: 1 408 enviados**, 98,08 % entregues, aberturas estimadas 89,37 %, clicadores 53,66 %, queixas 0,00 %, hard bounce 1,07 %; 16–22 nov: 388 enviados → +263 %; por dia 23 nov 126 · 24 167 · 25 254 · 26 177 · 27 284 · 28+29 400 juntos | 23–29 nov | Brevo |

### Alarmes

- Google sem recuperação nas páginas de prendas (0 impressões há ~3 semanas; alarme dos 14 dias continua disparado).
- Amazon: 51 cliques na semana, 0 pedidos.
- Brevo acima de 200 em 25, 27 e ~29 nov, nunca dois dias seguidos; sem risco de quota com o Starter. Hard bounce 1,07 % em vigia.
- Limites do worker: sem risco (máximo 144 convites num dia, longe do modo 1 email).

## 26 nov 2026 (quinta) · KPIs completos

Lido pelo `analista` entre as 7:47 e as 8:00 (Lisboa). Testes descontados: 25 nov 1 sorteio / 3 convites / 1 sorteou (indicado pelo gestor) e 26 nov 1 / 3 / 1 («Teste entrega 26 nov» do `suporte`, emails sapatinhonatal+e261/2/3, criado às 7:50).

### Os 5 números do gestor (semana a semana)

| Número | Esta semana | Semana anterior | Variação | Fonte e hora |
| --- | --- | --- | --- | --- |
| Sorteios reais por semana | **23–29 nov: 37 até agora** (23 nov 11 · 24 nov 11 · 25 nov 15 · 26 nov 0 reais até 7:58) | 16–22 nov: 27 | +37 % já em 3 dias | `/painel`, 7:50 e 7:58 |
| Receita de afiliados por semana | 19–25 nov: **0,00 €** (0 produtos pedidos) | 12–18 nov: 0,00 € | igual | Amazon Afiliados (atualizado 26 nov 02:43 CET), ~7:53 |
| Cliques do Google por semana | 18–24 nov: **7 cliques / 18 impressões** (todos os cliques na página inicial) | 11–17 nov: 0 / 7 | +7 cliques (base quase zero) | Search Console, ~7:48 |
| Backlinks publicados | **1** (TechBit) | 1 | igual | `gestao/kpis.md` (sem novos lidos hoje) |
| Sortearam ÷ convites | painel **68 %** (456 de 667, com testes); semana 23–29 reais 227 de 314 (72 %) | 25 nov: 63 %; 22 nov: 93 % | sobe com o Brevo pago (25 nov 118 de 132 reais) | `/painel`, 7:58 |

### Leituras

| Indicador | Valor | Período | Fonte | Lido a |
| --- | --- | --- | --- | --- |
| Painel (total, com testes) | 87 sorteios / 667 convites / 456 sortearam (68 %), 7,7 pessoas por sorteio; 23 de 87 com exclusões. Às 7:50: 86 / 664 / 455 (69 %) | até 26 nov, 7:58 | `/painel` | 26 nov, 7:58 |
| Painel por dia (sorteios / convites / sortearam / sem 2.º email) | 22 nov 22 / 163 / 55 / 0 · 23 nov 11 / 71 / 54 / 0 · 24 nov 11 / 111 / 55 / 0 · 25 nov 16 / 135 / 119 / 0 (1 / 3 / 1 teste) · 26 nov 1 / 3 / 2 / 0 (o sorteio é o teste do `suporte`) | 22 a 26 nov | `/painel` | 26 nov, 7:58 |
| Semana 23–29 nov (reais) | 37 sorteios, 314 convites, 227 sortearam | 23 a 26 nov, 7:58 | `/painel` menos testes | 26 nov |
| Limite e tamanho (total) | limite: até 5 € 8, até 10 € 34, até 15 € 2, até 20 € 16, até 30 € 2, mais de 30 € 7, sem limite 17; grupos: 3–5 35, 6–10 36, 11–20 11, 21–30 4 | até 26 nov | `/painel` | 26 nov |
| Google por dia (cliques / impressões) | 11 nov 0/0 · 12 0/0 · 13 0/3 · 14 0/1 · 15 0/0 · 16 0/3 · 17 0/0 · 18 0/2 · 19 0/0 · 20 0/1 · 21 0/1 · 22 0/1 · 23 2/4 · 24 5/9 (25 nov ainda sem dados) | 11 a 24 nov | Search Console | 26 nov, ~7:48 |
| Google 7 dias | 7 cliques / 18 impressões / CTR 38,9 % / posição 49,8. Páginas: / 7 / 8 / posição 4,5 · /regras-do-amigo-secreto/ 0 / 9 / 88,1 · /guias/ 0 / 1 / 68,0. Consultas visíveis: «amigo secreto» 0 / 8 / 98,0 · «amigo secreto natal» 0 / 1 / 68,0 (as consultas dos 7 cliques estão ocultas pelo Google) | 18 a 24 nov | Search Console | 26 nov |
| Google 28 dias | 65 cliques / 1,52 mil impressões / CTR 4,3 % / posição 12,4. Consultas: «prendas engraçadas para amigo secreto até 5€» 6 / 78 · «… até 10€» 1 / 10 · «roleta para amigo secreto» 1 / 6 · «prendas amigo secreto» 0 / 31 · «ideias prendas amigo secreto» 0 / 25 · «ideias prenda amigo secreto» 0 / 23 · «amigo secreto» 0 / 19 | 28 out a 24 nov | Search Console | 26 nov |
| Páginas de prendas desde a queda | **continuam a (quase) zero**: 11–24 nov só 1 impressão cada em /prendas-amigo-secreto-homem/, /prendas-amigo-secreto-mulher/, /prendas-amigo-secreto-colegas/ e /prendas-engracadas-amigo-secreto/ (posição 5–10); **0 impressões** em até 5 €, até 10 €, até 15 €, até 20 €, /ideias-de-prendas-amigo-secreto/ e última hora. 18–24 nov: 0 em todas | 11 a 24 nov | Search Console (páginas, 16 com impressões) | 26 nov, ~7:50 |
| Amazon | **novembro (1–25): 59 cliques**, 0 produtos pedidos, 0,00 €. Por dia: 18 nov 1 · 20 nov 2 · 22 nov 4 · 23 nov 3 · 24 nov 8 · **25 nov 27**. Últimos 7 dias (19–25 nov): **44 cliques**, 0 €; 12–18 nov: 4. 30 dias (27 out–25 nov): 60 cliques, 0 €. Por código (sapatinhonata-21 / sapatinhores-21 / sapatinhoredes-21): sem dados (não li o filtro; nas leituras anteriores devolvia 0 em todos) | 1 a 25 nov | Amazon Afiliados (atualizado 26 nov 02:43 CET) | 26 nov, ~7:53 |
| Brevo por dia (enviados / entregues) | **23 nov 126 / 124** (1 hard bounce, 1 soft) · **24 nov 167 / 165** (2 hard) · **25 nov 254 / 250** (2 hard, 1 soft, 1 bloqueado, 1 adiado) · 26 nov 5 / 5 até 7:55 (4 do teste). 23–25 nov: 547 enviados, 539 entregues (98,5 %), **0 queixas**, 5 hard bounces (0,9 %) | 23 a 26 nov | Brevo (estatísticas transacionais) | 26 nov, ~7:55 |
| Brevo 19–26 nov | 827 enviados, 97,58 % entregues, rejeitados 1,93 %, hard bounce 0,97 %, queixas 0 % | 19 a 26 nov | Brevo | 26 nov |
| Brevo créditos | Plano Starter: **9 832 emails restantes até 25/12/2026**; 0 créditos pré-pagos; 0 emails em fila | ciclo 25 nov–25 dez | Brevo («Uso e plano») | 26 nov, ~7:56 |
| Segundos emails por dia (estimativa: enviados − convites) | 25 nov ~119 (254 − 135), igual aos 119 que sortearam; 24 nov ~56. Longe dos 240 (modo 1 email) e dos 300 | 24 a 25 nov | Brevo + `/painel` | 26 nov |
| Meta Facebook | visualizações 18–24 nov **13** (11–17 nov: 12); visitas 18–24 nov 5. 30 dias (27 out–25 nov): 65 visualizações, 22 visualizadores, 119 visitas, **1 seguidor** (sem cancelamentos) | 27 out a 25 nov | Meta Business Suite (Estatísticas) | 26 nov, ~7:57 |
| Meta Instagram | visualizações 18–24 nov **39** (22 nov 22, 23 nov 10, 24 nov 7; 11–17 nov: 30). 30 dias: 133 visualizações, 13 visualizadores, 28 visitas ao perfil. Seguidores: sem dados (o painel mostra «‑‑») | 27 out a 25 nov | Meta Business Suite | 26 nov |
| Black Friday no /r (`/ir/amazon/*`) | **0 páginas vistas** nas últimas 24 h (filtro «path começa por /ir/amazon»). Todas as `/ir/`: 22 (/ir/prendas/ideias/ 5, /ir/email-prendas/ate-20/ 4, /ir/prendas/ate-5/ 4, /ir/prendas/ate-10/ 2, /ir/prendas/engracadas/ 2). As páginas `/ir/amazon/*` têm a mesma estrutura das `/ir/prendas/*` (que contam), por isso o 0 deve ser real | ~25 nov 8:00 a 26 nov 8:00 | Cloudflare Web Analytics (sessão aberta) | 26 nov, ~7:59 |
| Visitas ao site | 128 visitas / 187 páginas vistas nas últimas 24 h (+27 % visitas). Referenciadores: direto 113, sapatinho-natal.pt 59, google 9, app Gmail 6. Caminhos: / 66, /criar 33, ideias de prendas 12, até 20 € 12, até 5 € 9. Telemóvel 142 / computador 45; Portugal 169 | últimas 24 h | Cloudflare Web Analytics | 26 nov |

### Alarmes

- **Google sem recuperação:** 18–24 nov 7 cliques, todos na página inicial; páginas de prendas a 0 impressões há 14+ dias (desde 10–11 nov) → alarme dos 14 dias disparado em até 5 €, 10 €, 15 €, 20 €, ideias e última hora.
- **Brevo acima de 200 num dia:** 22 nov (218) e 25 nov (254), não seguidos. Com o Starter (9 832 restantes até 25 dez) não há risco de quota; ritmo dos últimos 3 dias ~180/dia → ~5 400 até 25 dez (estimativa).
- **Limites do worker:** sem risco. Máximo de convites num dia 163 (22 nov, teto 500); segundos emails ~119 a 25 nov (modo 1 email só aos 240). `sem 2.º email` = 0 em todos os dias.
- **Amazon:** cliques a subir (27 a 25 nov, 44 em 7 dias) mas **0 pedidos**; conversão 0 %. Black Friday no /r: 0 cliques nas primeiras horas.
- **Hard bounces:** 5 em 3 dias (0,9 %), sem queixas. Em vigia.

## Histórico

- 6 nov: secção «Medições reais» acrescentada na passagem da rotina das 10:40 para o gestor do PC.
- 30 out: KPIs criados. Ainda sem números de base; pedidos ao Diogo os dados atuais do Search Console, `/painel` e Amazon.
- 31 out a 6 nov (rotina das 10:40, leituras diárias no Chrome do PC; fonte entre parênteses):
  - Google (Search Console, 7 dias): 1 nov 5 cliques / 113 impressões / posição 15,3; 2 nov 7 / 168 / 14,5; 3 nov 9 / 276 / 14,1; 4 nov 16 / 383 / 13,8; 5 nov 20 / 492 / 12,7 (28 out–3 nov); 6 nov sem atualização do Google.
  - Sorteios (`/painel`, total): 1 nov 4 (17 convites); 2 nov 5 (24); 3 nov 7 (30); 4 nov 8 (40); 5 nov 10 (51, 73 % sortearam). 6 nov sem dados (domínio em baixo até ~11:00) e 1 sorteio de teste às 15:07.
  - Amazon (Associados): 2 cliques em novembro, 0 €. Meta: FB 1 seguidor; IG 0 até 4 nov, 1 desde 5 nov; 0 cliques em ligações.
  - Emails de backlinks (Gmail sapatinhonatal): 22 enviados, 7 lembretes, 5 agendados, 0 respostas até 6 nov.
- 6 nov: passagem da rotina das 10:40 para o gestor do PC.
- 6 nov, ~16:00 (analista): sorteios 31 out–6 nov = 8 (11 desde 30 out; 54 convites, 38 sortearam = 70 %); Amazon 30 dias: 3 cliques, 0 pedidos, 0 €; Google 28 out–3 nov: 20 cliques, 492 impressões, CTR 4,1 %, posição 12,7; Brevo 30 out–6 nov: 103 enviados, 100 % entregues, 0 devoluções e queixas (suporte). Sem alarmes. O /painel de 6 nov inclui sorteios de teste (descontar).
- 7 nov, manhã (analista): Google 29 out–4 nov: 25 cliques, 612 impressões, CTR 4,1 %, posição 12 (semana anterior 20 / 492). Painel: 13 sorteios / 60 convites, mas 6 nov = 3 sorteios / 9 convites, todos de teste; reais: 10 sorteios / 51 convites, 7 de 31 out a 6 nov, 0 a 6 nov, 0 a 7 nov até ~7:50. Amazon: 3 cliques em novembro, 0 €; aviso fiscal ainda por concluir. Sem alarmes.
- 9 nov, ~9:15 (analista, revisão de segunda): Google 2–8 nov 31 cliques / 992 impressões / CTR 3,1 % / posição 11,7 (semana anterior 9 / 276; +244 % cliques). Sorteios reais 2–8 nov: 6 (34 convites, 79 % sortearam); 0 reais a 6, 7 e 8 nov. Amazon novembro: 5 cliques, 0 €. Meta 1–7 nov: FB 8 visualizadores, IG alcance 4. Awin: sem dados (login). Alarmes: CTR 0 % em /regras-do-amigo-secreto/ (166 impressões, posição 8,3) e /roleta-amigo-secreto/ (66, 8,2); /prendas-ultima-hora-amigo-secreto/ sem impressões desde 31 out (faz 14 dias a 14 nov). Brevo e queda de cliques: sem alarme.
- 11 nov, manhã (analista): fim dos dias sem sorteios (1 real a 9 nov, 2 a 10 nov); Google 3–9 nov 39 cliques (+26 %); Amazon sem dados. Alarme: CTR ~0,5 % em /regras (189 impressões).
- 12 nov, manhã (analista, revisão de quinta): Google 4–10 nov 38 cliques / 999 impressões / CTR 3,8 % / posição 11,4 (+90 % face a 28 out–3 nov; estável face à leitura de 11 nov). Sorteios reais 9–11 nov: 4 (35 convites); total real 14 / 86 / 80 % sortearam; 12 nov só o teste do suporte (descontado). Amazon novembro 11 cliques, 0 €. Awin sem dados (login). Backlinks: 1. Alarmes: nenhum. /regras subiu para 1,2 % de CTR; /prendas-ultima-hora-amigo-secreto/ já tem 1 impressão (alarme dos 14 dias desligado); /troca-de-prendas-natal/ sem impressões (14 dias a 17 nov). Aviso canónico do Search Console: 3 URLs com ?utm_source=techbitpt, sem ação.
- 13 nov, manhã (analista, medição das ideias de 6/9 nov): sorteios reais 9–15 nov: 4 até agora (0 a 12 nov, 0 a 13 nov até ~7:50); total real 14 / 86 / 80–81 % sortearam. Google sem atualização (38 cliques, 4–10 nov). Amazon 6–12 nov: 9 cliques, 0 €; filtro por código não funciona. Ideias «organiza outro sorteio», «lembrete no calendário» e «prendas no resultado»: sem dados (não há medição de utm; o /r não tem links da Amazon). Cloudflare 7 dias: 209 visitas, 29 do Google. Sem alarmes.
- 16 nov, ~10:00–10:20 (analista, KPIs de segunda atrasados): painel lido; semana 9–15 nov 5 sorteios reais (6 na anterior, −17 %), 0 a 15 nov e 0 a 16 nov até ~10:00; total 20 / 104 / 85 (82 %). Cloudflare: as `/ir/` contam (vistas nas últimas 24 h), mas sem contagem por caminho. Search Console, Amazon, Awin e Meta: sem dados (Chrome bloqueado a meio). Privacidade: nos dados brutos da Web Analytics (API, 3 nov) aparece pelo menos um caminho `/r/<código>` completo, apesar de o painel só mostrar `/r` → para o gestor. Sem alarme do Brevo.
- 16 nov, ~12:05 (analista, Search Console sem filtros): impressões por dia 1–14 nov: 108, 108, 114, 142, 165, 175, 158, 132, 199, **28, 0, 0, 3, 1**; cliques 2, 7, 5, 5, 1, 5, 6, 3, 14, 4, 0, 0, 0, 0. Indexação (13 nov): 25 indexadas, 9 não (4 robots.txt, 3 canónica alternativa, 1 redirecionamento, 1 404). Sem ações manuais nem problemas de segurança. **Alarme: queda de impressões desde 10 nov.**
- 17 nov, ~8:00 (analista, leitura rápida e fecho das experiências de 13–16 nov): painel por dia 9–16 nov, sorteios / convites: 2 (1 teste) / 11, 2 / 13, 1 / 14, 1 teste / 3, 0 / 0, 1 / 3, 0 / 0, **2 / 41** (16 nov: grupos de 11–20 e de 21–30 pessoas); total 22 sorteios / 145 convites / 123 sortearam (85 %). Brevo 10–17 nov: 167 emails, 100 % entregues, 0 devoluções e queixas, máx. 81 a 16 nov. Google por dia 10–16 nov (cliques / impressões): 4/28, 0/0, 0/0, 0/3, 0/1, 0/0, 0/3 (posição 48 a 16 nov); 9–15 nov 18 cliques / 231 impressões (−42 % face a 2–8 nov). Amazon 30 dias (18 out–16 nov): 15 cliques, 0 pedidos, 0 €; 14–16 nov 1 clique; filtro por código devolve 0 em todos os códigos. Cloudflare 14–17 nov: /ir/grupo/, /ir/sorteio/, /ir/calendario/, /ir/guia/, /ir/emails/, /ir/exemplo/, /ir/org/ = 0; /exemplo/ 0; /org 49 a 16 nov; /ir/prendas/ideias/ 5, /ir/prendas/ultima-hora/ 2, /ir/prendas/ate-10/ 1 (15–16 nov).
- 18 nov, ~7:55–8:15 (analista): painel 23 / 154 / 144 (94 %); 17 nov 1 sorteio / 9 convites; 18 nov 0 até ~7:55. Cloudflare: /ir/org/, /ir/redes/, /ir/redes-prendas/, /ir/lembrete/, /ir/sorteio/ = 0 em 7 dias; /org 52 (3 dias); /r deixou de aparecer nas últimas 24 h. Google 10–17 nov 4 cliques / 35 impressões, sem recuperação. Amazon novembro 14 cliques, 0 €. Alarme: queda do Google continua. Brevo sem alarme.
- 19 nov, ~7:55–8:15 (analista, KPIs de quinta): painel 24 / 157 / 146 (93 %) com o teste do suporte de 19 nov (1 / 3); semana 16–22 nov 3 sorteios reais (9–15 nov: 5). Google 11–17 nov 0 cliques / 7 impressões, sem recuperação (dados só até 17 nov). Amazon novembro 15 cliques, 0 €. Cloudflare 7 dias: 371 visitas / 401 páginas vistas; google 2, ecosia 1, bing/duckduckgo/chatgpt 0. /ir/redes/, /ir/redes-prendas/, /ir/lembrete/, /ir/sorteio/ = 0 desde 17 nov. Bing Webmaster: dados ainda a processar. Alarmes: queda do Google continua; Brevo sem alarme.

- 22 nov, ~7:50 (gestor, leitura rápida): painel 26 / 184 / 172 (93 %); 21 nov 2 sorteios / 27 convites; 22 nov 0 até às 7:50; semana 16–22 nov 5 sorteios reais (9–15 nov: 5). Awin: 0 aprovadas, fechada (só Amazon). Google, Amazon e Cloudflare não lidos (domingo; KPIs completos a 23 nov).
- 23 nov, ~8:00 (analista, KPIs de segunda): Google 15–21 nov 0 cliques / 7 impressões / posição 58,3 (8–14 nov: 21 cliques → −100 %; sem recuperação; dados só até 21 nov). Painel (gestor): semana 16–22 nov 27 sorteios reais (9–15 nov: 5); 22 nov 22 / 163 / 55 (limite de 55 segundos emails atingido); total 48 / 347 / 230 (66 %). Brevo 22 nov 218 enviados (207 entregues), 21 nov 51 → alarme dos 200 só num dia (ainda não dois seguidos). Amazon novembro 21 cliques, 0 €. Meta 15–21 nov: FB 6 visualizadores, IG alcance 2. Origem do pico: Cloudflare sem dados (pede login); Google e Meta quase a zero, por isso o pico não veio daí. Alarmes: queda do Google; limite de segundos emails atingido; Brevo em vigia.
- 23 nov, ~17:15 (gestor, com o Diogo): Cloudflare Web Analytics 7 dias (17–23 nov): 412 visitas / 519 páginas vistas; últimas 24 h 171 visitas / 249 páginas vistas. Origem: direto 374, facebook.com 16 + m.facebook.com 12, app do Gmail 6, google 2. Telemóvel 290 / computador 122; Portugal 316. Páginas: / 206, /r 52, /criar 36, /org 32, ideias de prendas 21. Search Console 7 dias: 0 cliques / 7 impressões; 28 dias: 59 cliques / 1 510 impressões (quase tudo 1–10 nov).
- 24 nov, ~8:00 (analista + gestor): painel 59 / 418 / 280 (67 %); 23 nov 11 sorteios / 71 convites / 54 sortearam; semana 23–29 nov 11 até agora. Brevo 23 nov 126 enviados (124 entregues); 17–24 nov 433 enviados, 96,77 % entregues, 0 % queixas. Google 15–21 nov 0 cliques / 7 impressões / posição 58,3 (22–23 nov sem dados); 28 dias 59 cliques / 1,51 mil impressões. Amazon novembro 24 cliques, 0 €. Sem alarmes novos (queda do Google continua).
- 23 nov, ~8:00 (analista, KPIs de segunda): Google 15–21 nov 0 cliques / 7 impressões / posição 58,3 (8–14 nov: 21 cliques → −100 %; sem recuperação; dados só até 21 nov). Painel (gestor): semana 16–22 nov 27 sorteios reais (9–15 nov: 5); 22 nov 22 / 163 / 55 (limite de 55 segundos emails atingido); total 48 / 347 / 230 (66 %). Brevo 22 nov 218 enviados (207 entregues), 21 nov 51 → alarme dos 200 só num dia (ainda não dois seguidos). Amazon novembro 21 cliques, 0 €. Meta 15–21 nov: FB 6 visualizadores, IG alcance 2. Origem do pico: Cloudflare sem dados (pede login); Google e Meta quase a zero, por isso o pico não veio daí. Alarmes: queda do Google; limite de segundos emails atingido; Brevo em vigia.
- 25 nov, ~8:00 (analista + seo): painel 71 / 559 / 350 (63 %); 24 nov 11 sorteios / 111 convites / 55 sortearam (limite de 55 segundos emails atingido outra vez); 25 nov 1 / 30 / 15 até 7:50; semana 23–29 nov 23 até agora. Brevo 24 nov 167 enviados (98,8 % entregues, 0 queixas); 18–25 nov 614 enviados, 97,2 % entregues. Google (dados até 24 nov): 23 nov 2 cliques / 4 impressões, 24 nov 5 / 8, todos na página inicial; 20–24 nov páginas de prendas 0 impressões; 28 dias 61 cliques / 1,51 mil impressões; sem recuperação. Amazon novembro 32 cliques, 0 €. Backlinks publicados: 1.
- 26 nov, ~7:47–8:00 (analista, KPIs completos de quinta): ver secção «26 nov 2026 (quinta) · KPIs completos». Sorteios reais 23–29 nov 37 até agora (16–22 nov: 27); painel 87 / 667 / 456 (68 %). Google 18–24 nov 7 cliques / 18 impressões (11–17: 0 / 7), páginas de prendas ainda a 0. Amazon novembro 59 cliques, 0 €; 7 dias 44 cliques. Brevo 23/24/25 nov 126/167/254 enviados, 0 queixas, 9 832 restantes até 25 dez. /ir/amazon/* 0 em 24 h. Alarmes: Google sem recuperação; Amazon sem pedidos.
- 27 nov (leitura rápida), ~8:00–8:20 (analista): **Painel** (gestor, 7:50): total 100 / 786 / 539 (69 %); 26 nov 13 / 104 / 73 (inclui 1 / 3 / 1 de teste); 27 nov 1 / 18 / 12 até 7:50; semana 23–29 nov 50 sorteios reais até agora (16–22 nov: 27). **Amazon** (Afiliados, atualizado 27 nov 02:44 CET): 26 nov **3 cliques** (25 nov 27, 24 nov 8), 0 pedidos, 0,00 €; novembro 1–26 **62 cliques** (soma da tabela por dia), 0 pedidos, 0,00 €; 30 dias (28 out–26 nov) 63 cliques, 0 €. Por código: sem dados (só aparece sapatinhonata-21 no filtro). **Cloudflare Web Analytics** (dias UTC, sem bots; GraphQL da sessão do painel): páginas vistas / visitas por dia: 25 nov 183 / 124 · 26 nov 160 / 99 · 27 nov 10 / 8 (até ~8:10). Página inicial: 25 nov 65 pv · 26 nov 48 pv · 27 nov 3. /criar: 25 nov 30 pv · 26 nov 31 pv · 27 nov 3. **Início → /criar (pv /criar ÷ pv /): 25 nov 46 %, 26 nov 65 %** (meta ≥ 25 %; não é a mesma medida dos 17 % antigos, conta páginas vistas e não pessoas). **/ir/amazon/*: 0** a 25, 26 e 27 nov. **/ir/sorteio/: 0**. Outras /ir/: 25 nov 24 pv (prendas/engracadas 5, prendas/ideias 5, prendas/ate-5 4, email-prendas/ate-20 3…), 26 nov 17 pv (ir/grupo 4, prendas/ultima-hora 4, prendas/ate-20 3…). **Google** (Search Console, dados até 25 nov): 19–25 nov 12 cliques / 24 impressões / CTR 50 % / posição 39,2; por dia 23 nov 2/4 · 24 nov 5/9 · 25 nov 5/8. **Awin**: sem dados (pede login). Alarmes: Black Friday na Amazon a 0 cliques em 3 dias e cliques da Amazon caíram de 27 (25 nov) para 3 (26 nov); 0 pedidos em novembro. Limites de email sem risco (convites máx. 135/dia; segundos emails ≈ sortearam, máx. ~119).

- 28 nov (leitura rápida), ~7:45–8:00 (analista + suporte): **Painel:** 27 nov fechou com 14 sorteios / 144 convites / 137 sortearam, 0 «sem 2.º email»; 28 nov 2 / 18 / 11 até 8:00; total 115 / 930 / 675 (73 %); semana 23–29 nov 67 com testes (~65 reais; 16–22 nov: 27). **Brevo:** 27 nov 284 enviados, 275 entregues, 6 rejeitados; 21–28 nov 1 306 enviados, 97,47 % entregues, 0 % queixas. **Amazon** (atualizado 28 nov 02:45 CET): 27 nov (Black Friday) 7 cliques, 0 pedidos, 0 €; 1–27 nov 69 cliques, 0 pedidos, 0 €. **Google** (20–26 nov): 13 cliques / 27 impressões / posição 40,8; «amigo secreto» 9 impressões, 0 cliques, posição 99,6. **Cloudflare:** início → /criar 46 % / 65 % / 68 % (25/26/27 nov); /ir/sorteio/ 0, /ir/grupo/ 6, /ir/emails/ 0, /ir/lembrete/ 0 (25–27 nov); /ir/email*/ 5 (26–28 nov); /ir/amazon/* 0 reais (só o teste). **Meta** (FB, 29 out–26 nov): 66 visualizações, 23 pessoas, 1 seguidor novo.
- 29 nov (leitura rápida), ~7:55 (gestor): **Painel:** 28 nov fechou com 8 sorteios / 67 convites / 60 sortearam, 0 «sem 2.º email»; 29 nov 1 / 6 / 10 até 7:55; total 122 / 985 / 734 (75 %), 8,1 pessoas por sorteio; semana 23–29 nov 74 no painel (~71 reais; 16–22 nov: 27). Limites: até 5 € 12, até 10 € 43, até 15 € 5, até 20 € 23, até 30 € 4, mais de 30 € 9, sem limite 26. Amazon, Google e Brevo não lidos neste turno.
- 2 dez, ~8:00–8:20 (analista, leitura rápida): ver secção «2 dez 2026 (quarta)». **Amazon: 1.º pedido** (30 nov, 6,99 €, enviado a 1 dez, 0,28 € de ganhos; 30 dias 77 cliques); por código: sapatinhonata-21 46 cliques, «Other» (/r + redes) 31 cliques e o pedido. Google 24–30 nov 23 cliques / 53 impressões / posição 28,7; até 5 € 1 impressão (pos. 25). Cloudflare 1 dez 178 pv / 138 visitas; /ir/amazon/* 3, /ir/r/* 0, /ir/apoio/* 0, /ir/guia/ 19. BMC sem botão do café.
| Painel (noite) | **2 dez: 19 sorteios / 227 convites / 180 sortearam** (máximo de convites num dia); total 181 / 1 593 / 1 228 (77 %); semana 30 nov–6 dez 44 até agora | 2 dez, ~19:50 | `/painel` (gestor) |

- 3 dez, ~7:50–8:20 (analista, KPIs completos): ver secção «3 dez 2026 (quinta, KPIs completos)». Sorteios 30 nov–6 dez 46 até agora (+21 % nos mesmos dias); Amazon 26 nov–2 dez 0,28 € / 41 cliques, 2 dez 23 cliques («Other»); Google 25 nov–1 dez 18 cliques / 45 impressões (+157 %); sortearam 81 % na semana. /ir/r/etiquetas/ e /ir/r/pistas/ 0; prazo 2. Alarme: 201 segundos emails a 2 dez (84 % do modo 1 email).

## Leitura de 4 dez (analista) · fechos das experiências de 30 nov e 2 dez

Lido pelo `analista` a 4 dez, ~11:30–11:50 (Lisboa). Painel lido pelo gestor às 11:25. Cloudflare Web Analytics (RUM, sem bots, páginas vistas, dias UTC) via GraphQL da sessão do painel; confirmado com os pedidos HTTP da zona (httpRequestsAdaptiveGroups, eyeball). O `/r` deixou de ter contagem na Web Analytics desde ~17 nov: só se lê pelos pedidos HTTP. Amazon atualizado a 4 dez 02:34 CET. Search Console com dados até 2 dez.

### Números

| Indicador | 1 dez | 2 dez | 3 dez | 4 dez (até ~11:30) | Fonte |
| --- | --- | --- | --- | --- | --- |
| Painel: sorteios / convites / sortearam | 11 / 90 / 84 | 21 / 243 / 201 | 27 / 247 / 242 (3 «sem 2.º email») | 3 / 27 / 33 | `/painel` (gestor 11:25); total 213 / 1 883 / 1 524 (81 %) |
| Visitas ao site (páginas vistas / visitas) | 178 / 138 | 338 / 242 | **405 / 313** | 87 / 69 | Cloudflare RUM |
| / (pv) | 32 | 103 | 116 | 34 | Cloudflare RUM |
| /criar (pv) | 61 | 62 | 84 | 15 | Cloudflare RUM |
| /org (pv) | 5 | 16 | 44 | 1 | Cloudflare RUM |
| /r (pedidos HTTP 200 + 304, não são visitas) | 156 | 370 | 443 | — | Cloudflare HTTP |
| /ir/amazon/prazo/* (pv) | 0 | 2 (ate-15, ate-5) | 1 (livre) | 0 | RUM (HTTP: 0 / 2 / 1) |
| /ir/amazon/livre/* + ate-30 + ate-50 (pv) | 2 (livre/ate-50) | 0 | 2 (livre/ate-15, livre/ate-50) | 0 | RUM (HTTP: 1 / 0 / 2); ate-30 e ate-50: 0 |
| /ir/amazon/* todas (pv) | 2 | 4 | 5 | 0 | RUM (+ ate-10/velas 2 dez 2, 3 dez 1; ate-10/porta-chaves 3 dez 1) |
| /ir/grupo/ (pv) | 3 | 7 | 14 | 0 | RUM (HTTP: 8 / 9 / 22) |
| /ir/nao-recebi/ (pv) | 0 | 0 | 1 | 0 | RUM (HTTP: 2 / 7 / 3 pedidos, incluem redirecionamentos e possíveis robôs) |
| /ir/r/etiquetas/ + /ir/r/pistas/ | **0** | **0** | **0** | 0 | RUM e HTTP (0 pedidos de 1 a 3 dez) |
| /ir/org-lembrete/ (pv) | 0 | 1 | 2 | 5 | RUM (publicado 2 dez ~9:10) |
| /ir/org-perdido/ (pv) | 0 | 0 | 4 | 2 | RUM (publicado 3 dez) |
| /ir/prendas/ultima-hora/ (pv) | 4 | 2 | 8 | 1 | RUM |
| Amazon: cliques / pedidos | 2 / 0 | 23 / 0 | **13 / 1 (11,56 €)** | — | Amazon Afiliados; 26–30 nov: 3 · 7 · 3 · 0 · 3 (média 3,2/dia) |
| Amazon dezembro (1–3 dez) | 38 cliques, 1 pedido (3 dez, 11,56 €, ainda não enviado), 1 enviado (o de 30 nov, 6,99 €) → **ganhos 0,28 €** | | | | Amazon Afiliados |
| Amazon 30 dias (4 nov–3 dez) | 111 cliques, 2 pedidos, conversão 1,80 %, 18,55 € pedidos, 0,28 € ganhos. Por código: «Other» 65 cliques / 2 pedidos; sapatinhonata-21 46 / 0 | | | | Amazon Afiliados |
| Google (Search Console) | 0 cliques / 1 impressão | 6 / 15 | sem dados (ainda não há) | — | 7 dias 26 nov–2 dez: **19 cliques / 52 impressões / CTR 36,5 % / posição 22,9** (26 nov 1/3 · 27 1/4 · 28 3/11 · 29 6/11 · 30 2/7) |
| /criar ÷ sorteios (base «Colar a lista») | 5,5 (61 ÷ 11) | 3,0 (62 ÷ 21) | 3,1 (84 ÷ 27) | — | Cloudflare + `/painel`; 1–3 dez: **3,5** (207 ÷ 59) |

### Fechos

| Experiência | Meta (ideias.md) | Resultado 1–3 dez | Veredicto |
| --- | --- | --- | --- |
| Prazo de encomenda no /r | ≥ 5 visitas a /ir/amazon/prazo/ e cliques Amazon/dia acima de 26–30 nov | 3 visitas com 527 a sortear; Amazon 12,7 cliques/dia (3,2 antes), mas só 11 vistas em todas as /ir/amazon/* contra 38 cliques | **não resultou** (3 < 5; não é 0, por isso a regra de saída não dispara; a subida da Amazon não vem das ligações /ir/) |
| Amazon acima de 20 € e sem limite | ≥ 3 visitas somadas (ate-30, ate-50, livre) fica | 4 (todas «livre»; ate-30 e ate-50: 0); HTTP 3 | **resultou** (no limite) |
| Mensagem do grupo → /#entrar + /ir/nao-recebi/ | /ir/grupo/ ≥ 6 e /ir/nao-recebi/ ≥ 1; sortearam ÷ convites não desce face a 25–27 nov | /ir/grupo/ 24; /ir/nao-recebi/ 1 (HTTP 12 pedidos); sortearam ÷ convites 91 % (527 ÷ 580) contra 86 % (329 ÷ 383) | **resultou** |
| Etiquetas e pistas no /r | ≥ 5 somadas; 0 com ≥ 300 a sortear sai | 0 (também 0 pedidos HTTP) com 527 a sortear | **não resultou → sai** |
| Número real na inicial (publicado 2 dez ~9:10) | /criar ÷ (/ − /ir/grupo/) ≥ 60 %; sorteios/dia não descem face a 27–29 nov (14, 8, 16) | 2 dez 65 % (62 ÷ 96) · 3 dez 82 % (84 ÷ 102) · 4 dez 44 % até ~11:30 (15 ÷ 34); 2–4 dez 69 %. Sorteios 21 e 27 | **resultou** (provisório: 4 dez ainda a meio) |
| Lembrete da /org com /ir/org-lembrete/ (publicado 2 dez) | ≥ 2 visitas em 3 dias (com ≥ 50 vistas à /org) | 8 em 2–4 dez (1 · 2 · 5); /org 61 | **resultou** |

Nota para «Colar a lista»: a base de 1–3 dez já é 3,5 páginas vistas do /criar por sorteio (só 1 dez está acima de 4,5); a meta «de ~5,2 para ≤ 4,5» já está cumprida antes de publicar → precisa de outra meta.

Sem dados: /r em páginas vistas (Web Analytics não o conta desde ~17 nov; só pedidos HTTP); Search Console de 3 dez; origem dos cliques da Amazon por código (/r e redes juntos em «Other»).

## Leitura de 5 dez (analista, suporte) · 7:50–8:05

- /painel: 4 dez 20 sorteios / 210 convites / 186 sortearam / 0 «sem 2.º email»; total 230 / 2 066 / 1 682 (81 %); semana 30 nov–6 dez 93 até agora (14 · 11 · 21 · 27 · 20); limites: até 10 € 80, sem limite 48; grupos 6–10 pessoas 101.
- Amazon (relatório de 5 dez 02:35): 4 dez 10 cliques, 0 pedidos; enviado o pedido de 3 dez (11,56 € → 0,46 €). Dezembro 1–4: 48 cliques, 1 pedido, 0,74 € de ganhos. 30 dias: 121 cliques, 2 pedidos, 18,55 € de vendas.
- Cloudflare 4 dez: 380 vistas / 298 visitas; / 142, /criar 70 (÷ 20 sorteios = 3,5; 3 dez 3,1), /org 26, /ir/grupo/ 19, /ir/org-lembrete/ 7, /ir/org-perdido/ 4, /ir/amazon/* 1.
- Brevo: restam 7 183 créditos até 25 dez (gastos 2 817 no ciclo); 4 dez 405 enviados (210 + 195), 99,3 % entregues, 1 devolução definitiva, 0 spam. Ritmo 2–4 dez ~449/dia → modo 1 email ~15–16 dez; teto 9 600 ~20 dez.
- Sem dados: Amazon por código; /r em páginas vistas; Search Console.


## Leitura de 6 dez (analista, suporte) · 7:50–8:15

- /painel: 5 dez (sábado) 10 sorteios / 77 convites / 85 sortearam / 0 «sem 2.º email»; 6 dez até 7:55 0 / 0 / 5; total 240 / 2 143 / 1 767 (82 %), 8,9 pessoas por sorteio; **semana 30 nov–6 dez 103 sorteios** (14 · 11 · 21 · 27 · 20 · 10; 23–29 nov: 74 no painel, ~71 reais → +39 %). Limites: até 10 € 80, sem limite 53, até 20 € 29; grupos 6–10 pessoas 107; exclusões em 69 de 240.
- Brevo: restam **7 022 créditos** até 25 dez (gastos 2 978 no ciclo); 5 dez 162 enviados (77 convites + 85 segundos emails), 98,8 % entregues, 0 spam; 29 nov–6 dez 2 234 enviados, 99,1 % entregues, 0 % queixas; pontuação de entrega 89 («Excellent»). Modo 1 email não ligou. Ritmo 3–5 dez ~352/dia → modo 1 email ~19 dez, teto 9 600 ~24–25 dez (estimativa; com ~450/dia seria ~16 e ~20 dez).
- Cloudflare 5 dez: 198 vistas / 154 visitas; / 60, /criar 42 (÷ 10 sorteios = **4,2**; 4 dez 3,5), /org 11, /ir/grupo/ 6, /ir/email-prendas/ideias/ 6; /ir/org-perdido/ e /ir/amazon/* ≤ 3 cada (fora do top 15). Origens: direto 135, o próprio site 44, Facebook 6, chatgpt.com 5, Google 4.
- Amazon: **sem dados** (a extensão do Chrome passou a recusar afiliado-programa.amazon.es: «not allowed due to safety restrictions»).
- Sem dados: Search Console; /r em páginas vistas.


## 7 dez 2026 (segunda, KPIs completos)

Lido pelo `analista` (7:50–8:10) e pelo `suporte` (7:50–8:00). Search Console com dados até 5 dez. Amazon atualizado a 7 dez 02:35 CET (o site voltou a abrir no Chrome). Cloudflare em dias UTC, sem robôs. Awin: sem dados (pede login). **No /painel descontar o teste de entrega de hoje: 1 sorteio, 3 convites, 1 segundo email.**

### Os 5 números do gestor (semana a semana)

| Número | Esta semana | Semana anterior | Variação | Fonte e hora |
| --- | --- | --- | --- | --- |
| Sorteios por semana | **30 nov–6 dez (fechada): 119** (14 · 11 · 21 · 27 · 20 · 10 · 16) | 23–29 nov: 89 (linhas por dia do painel; os «74» da leitura de 6 dez estavam errados) | **+34 %** | `/painel`, ~7:52 |
| Receita de afiliados por semana | 30 nov–6 dez: **0,74 €** (2 pedidos, 18,55 € em vendas, 74 cliques) | 23–29 nov: 0,00 € (51 cliques) | +0,74 €; cliques +45 % | Amazon (7 dez 02:35); Awin sem dados |
| Cliques do Google por semana | 29 nov–5 dez: **27 / 56 impressões / CTR 48,2 % / posição 12,2** | 22–28 nov: 17 / 40 / 42,5 % / 34,5 | **+59 %** | Search Console |
| Backlinks publicados | 1 (TechBit; nenhum novo confirmado pelo `outreach`) | 1 | igual | `gestao/backlinks.md` |
| Sortearam ÷ convites | semana **89 %** (1 035 de 1 163); total 83 % (1 889 de 2 286) | 23–29 nov: 81 % | +8 pontos | `/painel` |

### Leituras

- /painel: 6 dez (domingo) **16 sorteios / 139 convites / 124 sortearam / 0 «sem 2.º email»**; total 257 / 2 286 / 1 889; 8,9 pessoas por sorteio; exclusões em 74 de 257; até 10 € 81, sem limite 56; grupos 6–10 pessoas 117.
- Google por dia: 29 nov 6/11 · 30 2/7 · 1 dez 0/1 · 2 dez 6/15 · 3 dez 7/13 · 4 dez 2/4 · 5 dez 4/5. Páginas: / 27 cliques (antes 16), 49 impressões; /regras-do-amigo-secreto/ 0/4 (antes 12). Pesquisas: «amigo secreto» 0/3 (antes 12); as dos 27 cliques estão ocultas.
- Cloudflare 6 dez: 267 pv / 200 visitas; / 63, /criar 61 (÷ 16 = 3,8), /org 27; /ir/org-perdido/ 3, /ir/amazon/* 3, /ir/grupo/ 1, /ir/nao-recebi/ 1; ideias 33, roleta 9, até 5 € 8. Origens: direto 178, próprio site 67, Facebook 6, Gmail 6, Google 4, chatgpt 3.
- **/criar ÷ sorteios 5–6 dez: 4,0** (103 ÷ 26; meta da «Colar a lista» ≤ 3,0; base 1–3 dez 3,5).
- Amazon por dia: 2 dez 23 · 3 13 · 4 10 · 5 3 · **6 dez 20** (0 pedidos). 30 dias: 143 cliques, 2 pedidos, 18,55 € em vendas, 0,74 € de ganhos.
- Brevo: **restam 6 757 créditos** até 25 dez (gastos 3 243); 6 dez 265 enviados (~126 segundos emails); 30 nov–7 dez 2 229 enviados, 98,97 % entregues, queixas 0,04 % (~1); pontuação 84 «Good» (antes 89). Ritmo 3 dias ~277/dia → modo 1 email ~21–23 dez (com ~450/dia ~16–17 dez); teto 9 600 não chega antes de 25 dez (estimativas).
- Teste de entrega (7:53): 3 convites e o 2.º email na caixa principal do Gmail.

### O que mudou

- Subiu: sorteios +34 %, sortearam 89 %, Google +59 % (posição 34,5 → 12,2), Amazon 0,74 € e +45 % cliques.
- Desceu: /criar ÷ sorteios (4,0 contra 3,5); «amigo secreto» no Google 3 impressões; pontuação de entrega do Brevo 89 → 84.

### Alarmes

- Nenhum grave. 1 queixa de spam na semana (vigiar). Modo 1 email longe (6 dez 126 contra 240).


## 8 dez 2026 (terça, leitura rápida)

Lido pelo `analista`, ~7:50–8:10 (Lisboa). Cloudflare Web Analytics (RUM, sem robôs, páginas vistas, dias UTC) via GraphQL da sessão do painel; a verificação pelos pedidos HTTP não correu neste turno. **No /painel descontar o teste de entrega de 7 dez: 1 sorteio, 3 convites, 1 segundo email.**

| Indicador | Valor | Fonte e hora |
| --- | --- | --- |
| Painel 7 dez (segunda) | **26 sorteios / 264 convites / 254 sortearam / 14 «sem 2.º email»** → reais **25 / 261 / 253** | `/painel`, ~7:52 |
| Painel 8 dez (até ~7:52) | 3 / 29 / 9 / 0 | `/painel` |
| Semana 7–13 dez até agora | 29 no painel (**28 reais**) | `/painel` |
| Totais | 285 sorteios / 2 575 convites / 2 149 sortearam (83 %), 9,0 pessoas por sorteio; exclusões em 84 de 285; até 10 € 87, sem limite 66; grupos 6–10 pessoas 127 | `/painel` |
| Cloudflare 7 dez | **419 páginas vistas / 316 visitas** (máximo até agora; 3 dez 405 / 313); / 144, /criar 63, /org 30 | Cloudflare RUM |
| /criar ÷ sorteios 7 dez | **2,5** (63 ÷ 25) | Cloudflare + `/painel` |
| /ir/* 7 dez | grupo/ 15, prendas/ate-5/ 11, prendas/engracadas/ 10, **nao-recebi/ 9**, prendas/ideias/ 9, email-prendas/ate-5/ 5, prendas/ultima-hora/ 5, email-prendas/ideias/ 4, guia/ 4, **org-perdido/ 4**, email/ 3, email-prendas/ate-15/ 2, prendas/ate-10/ 2, prendas/ate-15/ 1, email-prendas/ate-10/ 1 | Cloudflare RUM |
| /ir/amazon/* | **7 dez: 0** (nenhuma /ir/amazon/regresso-*); 6 dez 3 (livre/ate-15 2, ate-50/cafeteiras 1); 5 dez 2 | Cloudflare RUM |
| Cloudflare 5 e 6 dez (confirmação) | 198 / 154 e 267 / 200; /criar 42 e 61 | Cloudflare RUM |
| Google (Search Console, 30 nov–6 dez) | **25 cliques / 50 impressões / CTR 50 % / posição 8,6** (29 nov–5 dez: 27 / 56 / 48,2 % / 12,2); consultas visíveis: «prendas de natal até 5 €», «sorteio amigo secreto», «amigo secreto» (0 cliques / 1 impressão cada) | Search Console, ~8:05 |
| Amazon Associados | **sem dados** (a página dos relatórios não carregou no Chrome: página de erro, como a 6 dez) | — |

### Fecho de «Colar a lista»

- /criar ÷ sorteios **5–7 dez: 166 ÷ 51 = 3,3** (42 + 61 + 63 páginas vistas do /criar; 10 + 16 + 25 sorteios reais). Sem descontar o teste: 166 ÷ 52 = 3,2.
- Meta ≤ 3,0 → **não resultou** (melhor que a base de 1–3 dez, 3,5, mas acima da meta; 7 dez sozinho deu 2,5).

### Alarmes

- **Modo 1 email ligou a 7 dez:** 14 sorteados ficaram sem o 2.º email (254 sortearam, acima dos 240 segundos emails por dia). Volta sozinho hoje; é o primeiro dia acima do limite diário.
- Amazon sem dados pelo 2.º turno em 3 (6 e 8 dez): o fecho da «Procura na Amazon» (7–9 dez) fica sem a fonte principal se continuar assim. No site, /ir/amazon/* teve 0 vistas a 7 dez.


## 9 dez 2026 (quarta, leitura rápida)

Lido pelo `analista`, ~10:25–10:45 (Lisboa). Cloudflare Web Analytics pelo painel (sem robôs, dias UTC = Lisboa no inverno); a consulta GraphQL foi recusada (403) e leu-se pelo ecrã com filtros. 8 dez foi feriado (Imaculada Conceição). Sem informação de teste de entrega a descontar em 8 dez.

| Indicador | Valor | Fonte e hora |
| --- | --- | --- |
| Painel 8 dez (terça, feriado) | **12 sorteios / 101 convites / 91 sortearam / 0 «sem 2.º email»** (7 dez: 26 / 264 / 254 / 14) | `/painel`, ~10:25 |
| Painel 9 dez (até ~10:25) | 3 / 40 / 55 / 0 | `/painel` |
| Semana 7–13 dez até agora | 41 no painel (40 reais, descontado o teste de 7 dez) | `/painel` |
| Totais | 297 sorteios / 2 687 convites / 2 286 sortearam (85 %), 9,0 pessoas por sorteio; exclusões em 91 de 297; até 10 € 89, sem limite 68; grupos 6–10 pessoas 135 | `/painel` |
| Cloudflare 8 dez | **202 páginas vistas / 152 visitas** (7 dez 419 / 316); / 79, /criar 31, /org 18; ideias 16, até 10 € 11. Origens (visitas): direto 136, m.facebook 6, google 3, facebook 2, chatgpt 2 | Cloudflare RUM |
| /criar ÷ sorteios 8 dez | **2,6** (31 ÷ 12) | Cloudflare + `/painel` |
| /ir/* 8 dez | **21 no total**: email-prendas/ideias/ 3, prendas/ideias/ 3, **org-perdido/ 3**, prendas/engracadas/ 3, org-lembrete/ 2, email-prendas/ate-5/ 1, **amazon/livre/ate-15/ 1**, prendas/ate-5/ 1, email-prendas/ate-15/ 1, prendas/ate-10/ 1, email-prendas/ate-10/ 1, **prendas/ultima-hora/ 1**; **grupo/ 0, nao-recebi/ 0** | Cloudflare RUM |
| /ir/criar-convite/ («Recebeste um convite?») | **0** a 8 dez e 0 nas últimas 24 h (até ~10:35 de 9 dez) | Cloudflare RUM |
| /ir/amazon/* | 7 dez 0 · **8 dez 1** · 9 dez 0 até ~10:35 (nenhuma /ir/amazon/pesquisa/ nem /regresso-*) | Cloudflare RUM |
| Amazon Associados (ID de seguimento: Todos) | **7 dez 6 cliques · 8 dez 5 cliques, 0 pedidos**; 6 dez 20. Últimos 30 dias (9 nov–8 dez): 152 cliques, 2 pedidos, 18,55 € em vendas, 0,74 € de ganhos. Atualizado 9 dez 02:37 CET. Divisão por tag não lida | Amazon, ~10:40 |
| Google (Search Console, 1–7 dez) | **25 cliques / 47 impressões / CTR 53,2 % / posição 5,4** (30 nov–6 dez: 25 / 50 / 50 % / 8,6); consulta visível: «prendas de natal até 5 €» 0/1 | Search Console, ~10:42 |

### «Procura na Amazon» (mede 7–9 dez; fecho amanhã)

- /ir/amazon/* 7–9 dez até agora: **1 vista** (meta ≥ 10). Cliques Amazon 7–8 dez 11 (contra 33 em 5–6 dez, 23 em 2 dez) → até agora **não resultou** (falta o resto de 9 dez e a divisão por tag).

### Alarmes

- Nenhum grave. Brevo: 8 dez ~91 segundos emails (modo 1 email desligado). Google estável (25 contra 25).
- «Recebeste um convite?»: 0 cliques em /ir/criar-convite/ — confirmar se a frase está mesmo publicada no /criar real (está em `site/criar.html` desde 8 dez 8:01).


## 10 dez 2026 (quinta, KPIs completos)

Lido pelo `analista`, ~7:50–8:20 (Lisboa = UTC). `/painel` às ~7:55. Cloudflare Web Analytics pelo painel (sem robôs, dias UTC, lista de caminhos alargada a 15 itens). Amazon atualizado a 10 dez 02:37 CET. Search Console ainda só tem dados até 7 dez (igual à leitura de ontem). Awin: sem dados (pede login). Sem teste de entrega a descontar em 8–10 dez; na semana desconta-se só o teste de 7 dez (1 sorteio, 3 convites, 1 segundo email).

### Os 5 números do gestor (semana a semana)

| Número | Esta semana | Semana anterior | Variação | Fonte e hora |
| --- | --- | --- | --- | --- |
| Sorteios por semana | **7–13 dez até agora: 49 no painel (48 reais)** (26 · 12 · 11 · 0) | 30 nov–6 dez: 119; mesmos dias (seg–qua 30 nov–2 dez): 46 | seg–qua **+4 %** (48 contra 46) | `/painel`, ~7:55 |
| Receita de afiliados por semana | 7–9 dez: **0,00 €** (21 cliques, 0 pedidos) | 30 nov–6 dez: 0,74 € (74 cliques) | ritmo de cliques −15 % (7/dia contra 10,6/dia) | Amazon (10 dez 02:37); Awin sem dados |
| Cliques do Google por semana | 1–7 dez: **25 / 47 impressões / CTR 53,2 % / posição 5,4** | 24–30 nov: 23 / 53 / 43,4 % / 28,7 | **+9 %** | Search Console, ~8:15 (sem dados novos depois de 7 dez) |
| Backlinks publicados | 1 (TechBit; nenhum novo registado) | 1 | igual | `gestao/kpis.md` (último registo) |
| Sortearam ÷ convites | semana 7–9 dez **97 %** (488 de 503; inclui convites de dias anteriores); total **85 %** (2 375 de 2 785) | 30 nov–6 dez: 89 % | +8 pontos | `/painel` |

### Leituras

| Indicador | Valor | Fonte e hora |
| --- | --- | --- |
| Painel 9 dez (quarta, fechado) | **11 sorteios / 138 convites / 143 sortearam / 0 «sem 2.º email»** | `/painel`, ~7:55 |
| Painel 10 dez (até ~7:55) | 0 / 0 / 1 / 0 | `/painel` |
| Totais | 305 sorteios / 2 785 convites / 2 375 sortearam (85 %), 9,1 pessoas por sorteio; exclusões em 93 de 305; até 10 € 90, sem limite 73; grupos 6–10 pessoas 137 | `/painel` |
| Cloudflare 9 dez | **309 páginas vistas / 244 visitas** (8 dez 202 / 152); / 125, /criar 63, /org 12; engraçadas 18, até 10 € 11. Origens (páginas vistas): direto 222, próprio site 65, m.facebook 8, bing 6, chatgpt 3. Países: Portugal 187, Irlanda 66, Países Baixos 44, EUA 10 (pico de ~56 vistas perto das 16:00; Irlanda/Países Baixos podem ser robôs não filtrados) | Cloudflare RUM |
| /criar ÷ sorteios 9 dez | **5,7** (63 ÷ 11); 7–9 dez 3,3 (157 ÷ 48 reais) | Cloudflare + `/painel` |
| /ir/* 9 dez | **41 no total**: prendas/engracadas/ 10, prendas/ate-5/ 7, email/ 5, prendas/ideias/ 4, org-lembrete/ 3, email-prendas/ideias/ 2, grupo/ 2, email-prendas/ate-15/ 2, email-prendas/ate-5/ 1, guia/ 1, **amazon/livre/ate-50/ 1**, prendas/ate-10/ 1, email-prendas/ate-10/ 1, **prendas/ultima-hora/ 1**; org-perdido/ 0, nao-recebi/ 0 | Cloudflare RUM (lista completa: soma 41) |
| /ir/* 10 dez (0:00–7:45) | 0 | Cloudflare RUM |
| /ir/criar-convite/ («Recebeste um convite?») | **0 em 8, 9 e 10 dez (até 7:45)** | Cloudflare RUM |
| /ir/amazon/* | 7 dez 0 · 8 dez 1 · **9 dez 1** = **2 em 7–9 dez**; 0 /pesquisa/ e 0 /regresso-* | Cloudflare RUM |
| Amazon Associados (Todos) | **9 dez 10 cliques, 0 pedidos** (8 dez 5, 7 dez 6, 6 dez 20, 5 dez 3, 4 dez 10, 3 dez 13). Últimos 7 dias (3–9 dez): 67 cliques, 1 pedido (3 dez, 11,56 €), 0,46 € de ganhos (4 dez). Últimos 30 dias (10 nov–9 dez): **158 cliques, 2 pedidos, 18,55 € em vendas, 0,74 € de ganhos**, conversão 1,27 % | Amazon, ~8:10 |
| Amazon por ID de seguimento (30 dias) | sapatinhonata-21 **86 cliques**; sapatinhores-21 (/r e /sorteio) **14 cliques**; sapatinhoredes-21 **0**. Pedidos e dias por tag ocultos («volumes baixos»). Os 3 somam 100 de 158: 58 cliques sem tag atribuída no relatório (não se sabe a origem) | Amazon, ~8:12 |
| Search Console | dados só até 7 dez (sem novidade desde ontem); consulta visível: «prendas de natal até 5 €» 0/1; «amigo secreto» 0 (antes 12 impressões) | Search Console, ~8:15 |
| Awin | sem dados: pede login | — |

### Fechos de hoje

- **«Procura na Amazon» + «Ainda não tens a prenda?»** (medem 7–9 dez; meta ≥ 10 vistas em /ir/amazon/*): **2 vistas** (8 dez /ir/amazon/livre/ate-15/, 9 dez /ir/amazon/livre/ate-50/, ambas da caixa da 1.ª visita) e **0 em /ir/amazon/pesquisa/ e 0 em /ir/amazon/regresso-*** → **não resultou** (abaixo de 3 = regra de saída). Amazon (todas as tags) 7–9 dez 21 cliques, 0 pedidos (contra 46 em 2–4 dez e 33 em 5–6 dez); sapatinhores-21 só 14 cliques em 30 dias.
- **«Última hora» no /r** (mede 8–10 dez; meta ≥ 3 vistas de /ir/prendas/ultima-hora/ por 100 que sortearam; base 1,8): 8 dez 1 ÷ 91 = 1,1; **9 dez 1 ÷ 143 = 0,7**; 10 dez 0 até 7:45 → 8–9 dez **2 ÷ 234 = 0,9 por 100** → a caminho de **não resultou** (fecho oficial 11 dez com 10 dez inteiro). Cliques da Amazon não caíram para 0 (9 dez 10), por isso a linha não tem de sair por essa regra.
- «Recebeste um convite?» (/ir/criar-convite/): 0 em 3 dias.

### Alarmes

- Nenhum grave. Modo 1 email desligado (9 dez 143 segundos emails, abaixo de 240). Google sem queda (+9 %).
- **/criar ÷ sorteios 9 dez 5,7** (máximo recente; 7 dez 2,5, 8 dez 2,6): muita gente abre o /criar e não sorteia. Pode ser em parte tráfego estranho (Irlanda 66 e Países Baixos 44 vistas, pico às ~16:00); confirmar amanhã.
- Amazon: 58 dos 158 cliques de 30 dias não aparecem em nenhuma das 3 tags do relatório; o `afiliados` deve ver se há links sem tag ou com tag antiga.

- 10 dez, almoço (11:50): Brevo restam 5 741 créditos (gastos 4 259 no ciclo); faltam 3 421 para o modo 1 email do ciclo (7 680) e 3 341 para o teto (9 600). 9 dez: 0 devoluções definitivas, 0 spam, 1 bloqueado. Caixa sem novidades desde o teste das 9:16.


## 11 dez 2026 (sexta, leitura rápida, manhã)

Lido pelo `analista`, ~9:50–10:15 (Lisboa = UTC). `/painel` às ~9:52. Cloudflare Web Analytics pelo painel (sem robôs, dias UTC; filtros por país e caminho). Amazon atualizado a 11 dez 02:35 CET. **Testes a descontar:** 7 dez 1 sorteio / 3 convites; **10 dez 1 / 3** (teste das 9:16 do gestor; o das 7:49 falhou e não conta: o worker só conta depois de enviar). O sorteio de hoje (1 / 6) pode ser o teste do `suporte` (não confirmado).

| Indicador | Valor | Fonte e hora |
| --- | --- | --- |
| Painel 10 dez (quinta, falha do Brevo ~7:36–9:16) | **19 sorteios / 134 convites / 126 sortearam / 0 «sem 2.º email»** → reais **18 / 131** | `/painel`, ~9:52 |
| Painel 11 dez (até ~9:52) | 1 / 6 / 5 / 0 | `/painel` |
| Semana 7–13 dez até agora | 69 no painel (**67 reais**); seg–qui 68 painel / 66 reais contra 73 em 30 nov–3 dez (**−10 %**) | `/painel` |
| Totais | 325 sorteios / 2 925 convites / 2 505 sortearam (**86 %**), 9,0 pessoas por sorteio; exclusões em 95 de 325; até 10 € 94, sem limite 78; grupos 6–10 pessoas 148 | `/painel` |
| Cloudflare 10 dez | **342 páginas vistas / 249 visitas** (9 dez 309 / 244); / 161, /criar 68, /org 36; ideias 8, até 10 € 8. Origens: direto 236, próprio site 93, bing 6, google 3. Países: Portugal 221, **Irlanda 43, Países Baixos 37, Brasil 33**, EUA 4 | Cloudflare RUM |
| Tráfego fora de Portugal 10 dez | 121 vistas: / 72, /criar 28; **Windows 99 de 121, desktop 102**, Chrome com versões antigas e espalhadas (152–155; a atual é 158); picos às ~14:00 (Brasil 12) e **~16:00 (Países Baixos 25 + Irlanda 15)**, a mesma hora de 9 dez | Cloudflare RUM (filtro país ≠ PT) |
| /criar ÷ sorteios 10 dez | **3,8** (68 ÷ 18); sem o /criar de fora de Portugal **2,2** (40 ÷ 18) | Cloudflare + `/painel` |
| Cloudflare 11 dez (0:00–9:50) | 70 vistas: **46 de «Edge 122» em Windows sem versão** (Canadá 18, França 15, Alemanha 13, Polónia 4) a abrir /ir/email/ 15, /ir/email-prendas/ate-10/ 9, /criar e a página até 10 €; Portugal só 19 | Cloudflare RUM |
| /ir/* 10 dez | **42**: org-perdido/ 7, prendas/ideias/ 6, grupo/ 5, **prendas/ultima-hora/ 5**, guia/ 4 (resto não lido); Portugal 36, Brasil 6 | Cloudflare RUM |
| /ir/criar-convite/ («Recebeste um convite?») | **1 vista em 8 dez–11 dez 9:50** (0 em 8 e 9 dez; iPhone, vinda do próprio site) | Cloudflare RUM |
| /ir/amazon/* | **10 dez 4** (ate-15/puzzles, ate-15/canecas-termicas, ate-15/mantas, ate-5/meias; 3 do mesmo tipo de telemóvel Samsung) · 11 dez 4 até 9:50 | Cloudflare RUM |
| Amazon Associados (Todos) | **10 dez 5 cliques, 4 produtos pedidos, 7,97 € pedidos** (ganhos só quando enviados); 9 dez 10 / 0. Últimos 30 dias (11 nov–10 dez): **163 cliques, 6 pedidos, 26,52 € pedidos, 2 enviados, 18,55 € vendas, 0,74 € ganhos**. Divisão por tag não lida | Amazon, ~10:05 |
| Google (Search Console, 3–9 dez) | **23 cliques / 38 impressões / CTR 60,5 % / posição 5,8** (1–7 dez: 25 / 47 / 53,2 % / 5,4); consulta visível: «mensagem amigo secreto» 0/1 | Search Console, ~10:10 |

### Fecho da «última hora» no /r (mede 8–10 dez; meta ≥ 3 vistas de /ir/prendas/ultima-hora/ por 100 que sortearam; base 1,8)

- 8 dez 1 ÷ 91 · 9 dez 1 ÷ 143 · **10 dez 5 ÷ 126** → **8–10 dez 7 ÷ 360 = 1,9 por 100** (1 das 7 vem do Brasil) → **não resultou** (igual à base, abaixo da meta).
- Amazon não caiu: 10 dez 4 vistas em /ir/amazon/* e **4 produtos pedidos** na Amazon (primeiros pedidos desde 3 dez). Não se sabe por que tag vieram. A linha pode ficar (não estraga); não é ela que traz cliques.

### Tráfego estranho (9 e 10 dez)

- **Continuou a 10 dez** com o mesmo pico às ~16:00 (Países Baixos + Irlanda). Perfil de robô: quase só Windows de secretária, versões do Chrome antigas e variadas, sem origem (direto), só / e /criar. Conclusão: **muito provavelmente robôs que a Cloudflare não filtra**; inflacionam o /criar (sem eles, /criar ÷ sorteios 10 dez = 2,2, normal).
- **Hoje há outro padrão:** 46 vistas de «Edge 122» de Canadá/França/Alemanha/Polónia a abrir as ligações dos emails (/ir/email/, /ir/email-prendas/ate-10/). Parece um verificador automático de ligações de email (antivírus de empresa), não pessoas. Conta como cliques nos emails sem o ser.

### Alarmes

- Nenhum grave. Modo 1 email desligado (126 segundos emails a 10 dez). Sorteios seg–qui −10 % contra a semana passada (a falha do Brevo tirou ~1h40 da manhã de 10 dez).
- Google −8 % em cliques (23 contra 25), abaixo do alarme de −30 %.
- As vistas /ir/email* e /ir/* vindas de verificadores automáticos (hoje 24 das 31 /ir/*) estragam as medições das experiências por email: medir só Portugal ou excluir «Edge 122».

### 13 dez (noite, /painel)

- 12 dez: 7 sorteios, 84 convites, 85 sortearam. 13 dez (até ~21:50): 9 sorteios, 81 convites, 99 sortearam. 0 sem 2.º email.
- Semana 7–13 dez: 100 sorteios no painel (30 nov–6 dez: 119 → −16 %). Totais: 356 sorteios, 3 262 convites, 2 826 sortearam (87 %).
- Brevo: restam 4 911 créditos (13 dez 19:50).


## 14 dez 2026 (segunda, KPIs completos)

Lido pelo `analista`, ~8:00–8:40 (Lisboa = UTC). `/painel` lido pelo gestor às ~7:50 (números abaixo). Cloudflare Web Analytics pelo painel, **só Portugal** (filtro país = PT, sem robôs, dias UTC). Search Console com datas fixas 7–13 dez contra 30 nov–6 dez. Amazon atualizado a 14 dez 02:35 CET. Meta e Awin não lidos. Testes a descontar na semana: 7 dez 1 sorteio e 10 dez 1 sorteio (11 dez talvez 1, do `suporte`, não confirmado).

### Os 5 números do gestor (semana a semana)

| Número | Esta semana (7–13 dez) | Semana anterior (30 nov–6 dez) | Variação | Fonte e hora |
| --- | --- | --- | --- | --- |
| Sorteios por semana | **104** no painel (26 · 12 · 11 · 19 · 16 · 7 · 13) | 119 | **−13 %** | `/painel`, ~7:50 (gestor) |
| Receita de afiliados por semana | **1,58 € de ganhos** (63 cliques, 7 produtos pedidos, 37,70 € pedidos, 7 enviados) | 0,74 € (74 cliques, 2 pedidos) | ganhos **+113 %**; cliques −15 % | Amazon (14 dez 02:35 CET); Awin sem dados |
| Cliques do Google por semana | **17 / 31 impressões / CTR 54,8 % / posição 5,1** | 25 / 50 / 50 % / 8,6 | **−32 %** (alarme > 30 %) | Search Console, ~8:05 |
| Backlinks publicados | 1 (TechBit; nenhum novo registado) | 1 | igual | `gestao/kpis.md` / `backlinks.md` |
| Sortearam ÷ convites | semana **94 %** (985 de 1 043; inclui convites de dias anteriores); total **86 %** (2 876 de 3 325) | 89 % | +5 pontos | `/painel` |

### Leituras

| Indicador | Valor | Fonte e hora |
| --- | --- | --- |
| Painel por dia (sorteios / convites / sortearam / sem 2.º email) | 7 dez 26/264/254/14 · 8 dez 12/101/91/0 · 9 dez 11/138/143/0 · 10 dez 19/134/126/0 · 11 dez 16/178/142/0 · 12 dez 7/84/85/0 · 13 dez 13/144/144/0 · 14 dez (até 7:50) 0/0/5/0 | `/painel`, ~7:50 (gestor) |
| Totais | 360 sorteios / 3 325 convites / 2 876 sortearam (86 %); inclui alguns testes (< 20) | `/painel` |
| Cloudflare Portugal 7–13 dez | **1 472 páginas vistas / 1 026 visitas** (todos os países: 2,14 mil / 1,65 mil); / 441, /criar 258, /org 161; origens: direto 947, próprio site 446, bing 21, google 20, chatgpt 17 | Cloudflare RUM, ~8:15 |
| Cloudflare Portugal por dia (vistas / visitas) | 7 dez 326/227 · 8 dez 159/114 · 9 dez 187/122 · 10 dez 221/149 · 11 dez 291/202 · 12 dez 122/85 · 13 dez 166/127 | Cloudflare RUM (PT) |
| Página inicial (/) por dia, PT | 104 · 61 · 51 · 89 · 74 · 25 · 37 | Cloudflare RUM (PT) |
| /criar por dia, PT | 47 · 24 · 29 · 40 · 48 · 15 · **55** (13 dez: 41 das 55 vistas vêm de um só tipo de iPhone, Safari/iOS 26.6, quase todas diretas: muito provavelmente uma pessoa a recarregar; sem ele 14) | Cloudflare RUM (PT, filtro /criar) |
| /criar ÷ sorteios por dia | 1,8 · 2,0 · 2,6 · 2,2 · 3,0 · 2,1 · 4,2 (13 dez sem o iPhone repetido: 1,1) | Cloudflare (PT) + `/painel` |
| /org por dia, PT | 28 · 13 · 12 · 35 · 48 · 14 · 11 | Cloudflare RUM (PT) |
| /ir/grupo/, PT | 8–10 dez **5** · 11–13 dez **14** (4 vindas de teams.microsoft) | Cloudflare RUM (PT, filtro de caminho) |
| /ir/criar-ja/ («A troca é hoje ou amanhã?», todos os países) | **12 dez 0 · 13 dez 0 · 14 dez 0** (últimas 24 h até ~8:20) | Cloudflare RUM |
| Amazon Associados (Todos) por dia | 7 dez 6 · 8 dez 5 · 9 dez 10 · **10 dez 5 cliques / 4 pedidos (7,97 €)** · 11 dez 12 (4 enviados, 0,08 €) · **12 dez 8 cliques / 3 pedidos (29,73 €)** · 13 dez 17 cliques (3 enviados, 1,50 €) | Amazon, ~8:30 |
| Amazon últimos 30 dias (14 nov–13 dez) | **196 cliques, 9 produtos pedidos, conversão 4,59 %, 56,25 € pedidos e enviados, 0 devolvidos, 2,32 € de ganhos** | Amazon |
| Amazon por ID de seguimento | 30 dias: sapatinhonata-21 **125 cliques**, sapatinhores-21 **41**, sapatinhoredes-21 **0** (não aparece), «Other» 30 cliques com os **9 pedidos (56,25 €)**. Semana 7–13 dez: só «Other» 63 cliques / 7 pedidos (as tags ficam ocultas por volumes baixos) | Amazon |
| Google: páginas (7–13 dez) | / 17 cliques / 30 impressões (antes 25 / 46); 1 impressão cada: /amigo-secreto-criancas/, /origem-do-amigo-secreto/, até 10 €, /regras-do-amigo-secreto/, /guias/, /pistas-e-mensagens-amigo-secreto/ | Search Console |
| Google: pesquisas (últimos 7 dias disponíveis) | «sapatinho amigo secreto» 4 cliques / 6 impressões; «mensagem amigo secreto» 0/1; «amigo secreto» 0 (antes 3) | Search Console |
| Meta, Awin | sem dados (não lidos hoje) | — |

### Fecho da «Ainda vais a tempo da Consoada» (início, mede 11–13 dez contra 8–10 dez)

- Regra da ideia: /criar ÷ (/ − /ir/grupo/) em 11–13 dez pelo menos igual ao de 8–10 dez; abaixo por mais de 5 pontos, sai.
- **8–10 dez:** /criar 93 ÷ (/ 201 − grupo 5) = **47 %**.
- **11–13 dez:** /criar 118 ÷ (/ 136 − grupo 14) = 97 %; **sem as 41 vistas repetidas do iPhone de 13 dez: 77 ÷ 122 = 63 %** (+16 pontos).
- Sorteios por dia (sinal): 8–10 dez 42 no painel (41 reais) = 14,0 por dia → 11–13 dez 36 = 12,0 por dia (−14 %). Mas a página inicial caiu mais (−32 %: 201 → 136 vistas, PT), por isso os sorteios por 100 vistas da inicial subiram de **20 para 26**.
- **Veredicto: resultou (sinal fraco).** Cumpre a regra com folga mesmo sem o iPhone repetido; os sorteios caíram menos do que o tráfego. Números pequenos (3 dias, ~120 vistas da inicial) e sem grupo de controlo: não prova que foi a frase, mas não há sinal contra. Pode ficar até 24 dez como estava previsto.

### Alarmes

- **Google −32 % em cliques** (17 contra 25; impressões 31 contra 50). Passa o limite de −30 %, mas são números pequenos e quase só pesquisas pelo nome («sapatinho amigo secreto»); coincide com o fim do pico de pesquisa (10 dez). Não pede ação de conteúdo agora.
- **/criar inflacionado a 13 dez** por um só iPhone (41 vistas): não é tráfego real de várias pessoas; ignorar nas medições do /criar de 13 dez (afeta o fecho do aviso dos emails de empresa, 16 dez).
- **/ir/criar-ja/ 0 vistas** em 12–14 dez (meta ≥ 3 em 15–17 dez).
- Modo 1 email desligado desde 8 dez (0 «sem 2.º email»). Amazon melhor semana de sempre em ganhos (1,58 €), mas os 7 pedidos aparecem todos em «Other» (não se sabe de que tag vieram).

### 15 dez (manhã, só Brevo; Chrome desligado)

- Brevo: restam 4 570 créditos até 25 dez (14 dez 7:48: 4 714). 14 dez: ~150 envios, 0 recusas 555 5.5.2 (aviso de acentos publicado 14 dez ~16:00), 0 bloqueados, 2 hard bounces 550 5.1.1, 2 soft (caixa cheia).
- `/painel`, Cloudflare, Amazon e Google: sem dados (Chrome do PC desligado).

### 16 dez (manhã, `analista`)

Lido ~7:40–7:50 (Lisboa = UTC). **Cloudflare, Brevo (site) e Amazon Associados pediram login no Chrome** (sessões expiradas): sem dados dessas páginas. O Brevo foi lido pela ligação direta ao Brevo (API: conta e registo de eventos dos emails), sem login.

| Indicador | Valor | Fonte e hora |
| --- | --- | --- |
| Cloudflare: /, /criar, /org (PT) e /ir/criar-ja/ em 13, 14 e 15 dez | **sem dados** (dash.cloudflare.com pede login) | Cloudflare, ~7:40 |
| Brevo: créditos que restam até 25 dez | **4 418** (15 dez 19:50: 4 439 → 21 gastos durante a noite) | Brevo API, ~7:45 |
| Recusas de servidores de empresa (550 5.7.x, «política da organização») | **9–11 dez: 2** (ambas a 9 dez) · 12 dez: 0 · **13–15 dez: 0** · 16 dez até ~7:45: 0 | Brevo, eventos softBounces/hardBounces 9–16 dez |
| «Bloqueados» pelo Brevo (moradas que já tinham falhado antes; não é o servidor da empresa) | 9–11 dez 7 (9: 1, 10: 3, 11: 3) · 13–15 dez 2 (ambos 13 dez) · 16 dez 0 | Brevo, eventos blocked |
| Adiados pela empresa (451, Mimecast e servidor de universidade; temporário) | 12 dez 20 (quase todos de um só grupo de empresa, Mimecast) · 13 dez 2 · 14 dez 2 · 15 dez 1. Verifiquei 1: entregue 1 min depois, aberto e clicado. Não são recusas | Brevo, eventos deferred |
| Recusas por acentos (555 5.5.2) | 13 dez 2 (a mesma morada com acento, 2 grupos) · **14 dez 0 · 15 dez 0 · 16 dez até ~7:45: 0** | Brevo, eventos softBounces |
| Hard bounces (morada não existe / conta suspensa) | 9 dez 0 · 10 dez 4 · 11 dez 3 · 13 dez 1 · 14 dez 2 · 15 dez 1 | Brevo, eventos hardBounces |
| Erros de envio | 0 em 9–16 dez | Brevo, eventos error |
| Amazon Associados (14 e 15 dez, dezembro até agora) | **sem dados** (afiliados.amazon.es pede login) | Amazon, ~7:42 |

### Fecho de «A troca é hoje ou amanhã?» (/ir/criar-ja/, meta ≥ 3 vistas em 13–15 dez)

- O que se sabe: **0 vistas** a 12 dez, 13 dez e 14 dez até ~8:20 (leitura de 14 dez). Falta 14 dez depois das 8:20 e todo o 15 dez: sem dados (Cloudflare pede login).
- **Veredicto: sem veredicto hoje** (não há números de 14 dez à tarde nem de 15 dez). Com o que se viu (0 em 2 dias e meio), a tendência é **sai**. Fecha-se com uma leitura do Cloudflare quando o Diogo voltar a entrar.

### Fecho do aviso «Alguns emails de empresa recusam mensagens de fora» (/criar, publicado 12 dez ~8:35)

- /criar ÷ sorteios 13–15 dez: **sem dados** (Cloudflare pede login). Só os sorteios do painel (gestor): 13 dez 13, 14 dez 11, 15 dez ~3 (1 teste).
- Recusas de servidores de empresa (550 5.7.x): **9–11 dez 2 → 13–15 dez 0** (12 dez 0). Os «bloqueados» do Brevo também desceram (7 → 2), mas são moradas que já tinham falhado, não empresas.
- **Veredicto: fica (sinal fraco).** As recusas de empresa foram a zero depois do aviso e o aviso não estraga nada; mas são números muito pequenos (2 contra 0) e falta a parte do /criar ÷ sorteios para saber se o aviso afasta gente.

### Alarmes

- **Sessões expiradas no Chrome: Cloudflare, Brevo (site) e Amazon Associados pedem login.** O Diogo tem de voltar a entrar para haver leituras do tráfego e da Amazon.
- **15 dez só ~3 sorteios no painel** (14 dez 11, 13 dez 13): queda forte, a confirmar no /painel ao fim do dia.
- Brevo sem alarme: 21 créditos gastos durante a noite; 4 418 chegam até 25 dez. Recusas por acentos a 0 desde o aviso de 14 dez.


## 17 dez 2026 (quinta, KPIs)

Lido ~7:55–8:30 (Lisboa = UTC) pelo `analista`. Painel lido pelo gestor às 7:50. Amazon, Search Console e Cloudflare voltaram a abrir com sessão; **Awin pede login** (sem dados).

### Resumo

| KPI | Valor | Antes | Variação | Fonte |
| --- | --- | --- | --- | --- |
| Sorteios 14–16 dez | **26** (11 · 9 · 6; inclui 1 teste a 15 dez → 25 reais) | 11–13 dez: 36 | **−28 %** | `/painel`, 7:50 (gestor) |
| Totais | 386 sorteios / 3 523 convites / 3 097 sortearam (**88 %**) | 14 dez: 86 % | +2 pontos | `/painel` |
| Amazon 10–16 dez | **52 cliques, 8 produtos pedidos (47,61 €), 8 enviados, 1,88 € de ganhos** | 3–9 dez: 67 cliques, 1 pedido (11,56 €), 0,46 € | ganhos ×4; cliques −22 % | Amazon (atualizado 17 dez 08:33 CET), soma dos dias |
| Amazon dezembro (1–16 dez) | **144 cliques, 9 pedidos (59,17 €), 10 enviados, 0 devolvidos, 2,62 € de ganhos** | — | — | Amazon, soma dos dias |
| Google (últimos 7 dias disponíveis, 9–15 dez) | **16 cliques / 27 impressões / CTR 59,3 % / posição 2,7** | 2–8 dez: 28 / 51 (soma dos dias) | **−43 % cliques** (alarme), −47 % impressões | Search Console, ~8:10 |
| Cloudflare PT 14–16 dez | **349 vistas / 251 visitas** (todos os países 464 / 344) | 11–13 dez: 579 vistas | −40 % vistas | Cloudflare RUM, ~8:20 |
| Awin | **sem dados** (pede login) | — | — | ui.awin.com, ~8:30 |

### Leituras

| Indicador | Valor | Fonte e hora |
| --- | --- | --- |
| Painel por dia (sorteios / convites / sortearam / sem 2.º email) | 14 dez 11/65/86/0 · 15 dez 9/76/77/0 (1 teste: 1 sorteio, 3 convites, 1 sorteou) · 16 dez 6/57/63/0 | `/painel`, 7:50 (gestor) |
| Amazon por dia (cliques / pedidos / ganhos) | 10 dez 5/4/0 · 11 dez 12/0/0,08 € · 12 dez 8/3 (29,73 €)/0 · 13 dez 17/0/1,50 € · **14 dez 1/1 (9,91 €)/0,30 €** · 15 dez 7/0/0 · 16 dez 2/0/0 | Amazon, agrupado por data (os ganhos contam no dia do envio; a Amazon avisa que dias com volumes baixos podem ter valores ocultos) |
| Amazon últimos 30 dias (17 nov–16 dez) | 205 cliques, 10 pedidos, conversão 4,88 %, 66,16 € pedidos e enviados, 0 devolvidos, **2,62 € de ganhos** | Amazon |
| Google por dia (cliques / impressões) | 9 dez 1/2 · 10 dez 2/5 · 11 dez 6/7 · 12 dez 1/4 · 13 dez 2/4 · 14 dez 4/5 · **15 dez 0/0** (provavelmente ainda incompleto) | Search Console, 28 dias por dia |
| Google: pesquisas 9–15 dez | só «sapatinho amigo secreto» 8 cliques / 10 impressões (as outras ficam ocultas por serem raras) | Search Console |
| Cloudflare PT por dia (vistas) | 14 dez 174 · 15 dez 119 · 16 dez 56 (16 dez por diferença: 349 − 174 − 119) | Cloudflare RUM (PT) |
| Página inicial (/) PT | 14 dez 65 · 15 dez 31 · 16 dez 20 (total 116) | Cloudflare RUM (PT) |
| /criar PT | 14 dez 31 · 15 dez 17 · 16 dez 10 (total 58) | Cloudflare RUM (PT) |
| /org PT | 14 dez 15 · 15 dez 11 · 16 dez 2 (total 28) | Cloudflare RUM (PT) |
| / → /criar (PT, 14–16 dez) | 58 ÷ 116 = **50 %** (8–10 dez 47 %; 11–13 dez 57 % sem o iPhone repetido) | Cloudflare (PT) |
| /criar ÷ sorteios | 2,8 · 1,9 · 1,7 (3 dias: 58 ÷ 26 = **2,2**) | Cloudflare (PT) + `/painel` |
| Outras páginas PT 14–16 dez | /prendas-amigo-secreto-ate-15-euros/ 21 (16 a 15 dez) · /ideias-de-prendas-amigo-secreto/ 17 | Cloudflare RUM (PT) |
| Origens PT 14–16 dez | direto 225, próprio site 98, bing 10, chatgpt 7, google 4 | Cloudflare RUM (PT) |
| /ir/grupo/ PT 14–16 dez | **7** | Cloudflare RUM (filtro de caminho + PT) |
| /ir/criar-ja/ (todos os países) | **12–16 dez: 0** · últimas 24 h até ~8:00 de 17 dez: 0 | Cloudflare RUM (filtro de caminho) |
| Meta | não lido (fora do pedido de hoje) | — |

### Fecho de «A troca é hoje ou amanhã?» (/ir/criar-ja/, meta ≥ 3 vistas)

- **0 vistas de 12 a 16 dez** (todos os países, filtro exato do caminho; o mesmo filtro dá 7 vistas em /ir/grupo/, por isso funciona).
- **Veredicto: sai.** Ninguém clicou no link em 5 dias.

### Fecho do aviso «Alguns emails de empresa recusam mensagens de fora» (parte do /criar)

- /criar ÷ sorteios 14–16 dez = **2,2** (8–10 dez: 2,0–2,6 por dia). Não há sinal de que o aviso afaste gente do sorteio.
- Juntando às recusas de empresa a 0 (leitura de 16 dez): **fica.**

### Alarmes

- **Google −43 % em cliques** (16 contra 28) e −47 % em impressões; 15 dez com 0/0, talvez ainda incompleto. Quase só pesquisas pelo nome; é o fim da época de pesquisa, não pede ação de conteúdo.
- **Tráfego e sorteios a descer**: página inicial PT 65 → 31 → 20 por dia; sorteios 11 → 9 → 6. Normal para a semana antes do Natal, mas é a tendência.
- Amazon: 14–16 dez só 10 cliques e 1 pedido (a semana boa foi 10–13 dez).
- Awin pede login no Chrome.

## Leitura rápida de 18 dez 2026 (gestor, 7:49)

| Indicador | Valor | Fonte |
| --- | --- | --- |
| Sorteios / convites / sortearam | 17 dez 8 / 58 / 57 (1 sorteio e 3 convites de teste) · 18 dez até 7:49 2 / 6 / 3 (1 / 3 / 1 de teste) | `/painel` |
| 14–17 dez | 34 sorteios (**31 reais**); 7–10 dez: 68 (−54 %) | `/painel` |
| Totais | 396 / 3 587 / 3 157 (**88 %**) | `/painel` |
| Amazon 1–17 dez | 149 cliques, 10 produtos pedidos e enviados, **2,62 €** | Amazon Associados |
| Google, Cloudflare, Brevo, Awin | não lidos hoje (Brevo no Chrome pede login) | — |

## Leitura rápida de 18 dez 2026, noite (gestor, ~19:48)

| Indicador | Valor | Fonte |
| --- | --- | --- |
| 18 dez (até ~19:48) | 7 sorteios / 63 convites / 52 sortearam (6 / 60 / 51 sem o teste) | `/painel` |
| 14–18 dez | 41 sorteios (**37 reais**) | `/painel` |
| Totais | 401 / 3 644 / 3 206 (**88 %**) | `/painel` |

## Total de visitas desde o início (Claude, 18 dez ~21:55)

| Indicador | Valor | Fonte |
| --- | --- | --- |
| Visitas 25 out–18 dez | **5 337** (Portugal 3 590) | Cloudflare RUM (sem bots, estimativa por amostragem) |
| Páginas vistas | **7 000** (Portugal 5 131) | Cloudflare RUM |
| Visitas por semana | 25 out 140 · 1 nov 210 · 8 nov 230 · 15 nov 250 · 22 nov 710 · 29 nov 1 270 · 6 dez 1 700 · 13–18 dez 827 | Cloudflare RUM |
| Origens | direto/email 4 693 · Google 186 · Facebook 186 · Bing 87 · Gmail app 76 · ChatGPT 45 · forumscp 30 · Instagram 11 · DuckDuckGo 10 | Cloudflare RUM |

## Leitura rápida de 19 dez 2026 (gestor, ~7:50)

| Indicador | Valor | Fonte |
| --- | --- | --- |
| 18 dez (dia completo) | 9 sorteios / 72 convites / 68 sortearam (8 / 69 / 67 sem o teste) | `/painel` |
| 12–18 dez | 63 sorteios (**59 reais**); 5–11 dez: 110 (com testes) | `/painel` |
| Totais | 403 / 3 653 / 3 222 (**88 %**) | `/painel` |
| Amazon 12–18 dez | 41 cliques, 5 produtos pedidos, **2,02 €** (dezembro até 18 dez: 2,84 €) | Amazon Associados, por data |
| Google 11–17 dez | **17 cliques** / 26 impressões, posição 3 (9–15 dez: 16 cliques) | Search Console |
| Brevo, Cloudflare, Awin | não lidos hoje (Brevo no Chrome pede login) | — |

## Leitura rápida de 20 dez 2026 (gestor, ~7:46)

| Indicador | Valor | Fonte |
| --- | --- | --- |
| Google 12–18 dez | **11 cliques** / 21 impressões, posição 10,2 (11–17 dez: 17 cliques / 26 impressões) | Search Console |
| Google por dia (cliques) | 12 dez 1 · 13 dez 2 · 14 dez 4 · 15 dez 0 · 16 dez 2 · 17 dez 2 · 18 dez 0 | Search Console |
| Sorteios de 19 dez | **sem dados** (o `/painel` pede a palavra-passe) | — |
| Amazon, Brevo, Meta | **sem dados** (pedem login) | — |
| Teste de hoje | 1 sorteio e 3 convites a descontar em 20 dez | «Teste entrega 20 dez» |
