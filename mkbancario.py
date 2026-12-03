"""Gera src/bancario.template.html a partir de src/index.template.html (mesmo CSS/JS), trocando textos e imagens."""
import re, json

s = open('src/index.template.html').read()

def sec(start, end, new):
    global s
    i = s.index(start); j = s.index(end, i)
    s = s[:i] + new + s[j:]

def r(a, b):
    global s
    assert a in s, a[:80]
    s = s.replace(a, b)

WA = '<span class="ic"><svg width="18" height="18"><use href="#i-wa"/></svg></span>'
CHK = '<svg width="22" height="22"><use href="#i-check"/></svg>'

FAQ = [
 ("O que é revisão de contrato bancário?",
  "É a análise técnica do contrato para verificar se as taxas de juros, as tarifas, os encargos e a forma de cálculo das parcelas correspondem ao que foi contratado e ao que a lei e os tribunais admitem. Se houver cobrança indevida, ela pode ser discutida com o banco ou na Justiça."),
 ("Quais documentos são necessários para a análise?",
  "Em geral, o contrato ou a cédula de crédito, os extratos da conta, os boletos ou demonstrativos das parcelas e os aditivos ou renegociações anteriores. Se a empresa não tiver o contrato, é possível pedir uma cópia à instituição financeira."),
 ("É possível renegociar o prazo do capital de giro?",
  "Os bancos costumam oferecer renegociação e alongamento de prazos, mas as condições variam conforme o contrato, as garantias e a situação da empresa. A orientação jurídica ajuda a avaliar a proposta antes de assinar, incluindo taxa, carência e garantias exigidas."),
 ("O que é o Pronampe?",
  "É o Programa Nacional de Apoio às Microempresas e Empresas de Pequeno Porte, criado pela Lei 13.999/2020, que oferece crédito com garantia do Fundo Garantidor de Operações (FGO). As possibilidades de renegociação e prorrogação dependem das regras do programa e da instituição financeira."),
 ("Empréstimos pessoais usados na empresa podem ser analisados juntos?",
  "Sim. É comum o empresário usar crédito pessoal para cobrir o caixa da empresa. Analisar em conjunto as dívidas da pessoa física e da empresa ajuda a entender o quadro completo e a definir prioridades."),
 ("Revisar o contrato significa parar de pagar as parcelas?",
  "Não. Deixar de pagar sem orientação pode gerar juros de mora, negativação e cobrança judicial. Qualquer decisão sobre os pagamentos deve ser tomada depois da análise do caso."),
 ("A empresa precisa entrar na Justiça?",
  "Nem sempre. Muitas situações podem ser resolvidas por negociação com a instituição financeira. A ação judicial é avaliada quando há cobranças indevidas ou quando a negociação não é possível."),
 ("O atendimento pode ser feito na minha empresa?",
  "O escritório fica em Limeira e atende presencialmente, com agendamento. Para empresas de Limeira e região, é possível combinar uma visita."),
]

# ---------- head ----------
r('<title>Advogado Criminalista em Limeira | Francisco Ramos Advogados</title>',
  '<title>Direito Bancário para Empresas em Limeira | Francisco Ramos Advogados</title>')
s = re.sub(r'<meta name="description" content="[^"]*">',
  '<meta name="description" content="Revisão de contratos bancários e renegociação de dívidas de empresas: capital de giro, empréstimos e Pronampe. Atendimento em Limeira e região. Fale com um advogado.">', s, 1)
s = re.sub(r'<meta property="og:title" content="[^"]*">',
  '<meta property="og:title" content="Francisco Ramos Advogados | Direito Bancário para empresas em Limeira e região">', s, 1)
s = re.sub(r'<meta property="og:description" content="[^"]*">',
  '<meta property="og:description" content="Revisão contratual e renegociação de capital de giro, empréstimos e Pronampe para empresas de Limeira, Piracicaba, Iracemápolis e Cordeirópolis.">', s, 1)
r('href="/assets/img/hero-880.webp" imagesrcset="/assets/img/hero-560.webp 560w, /assets/img/hero-880.webp 880w, /assets/img/hero-1100.webp 1100w"',
  'href="/assets/img/bnc-hero-880.webp" imagesrcset="/assets/img/bnc-hero-560.webp 560w, /assets/img/bnc-hero-880.webp 880w"')
# JSON-LD
i = s.index('<script type="application/ld+json">'); j = s.index('</script>', s.index('<script type="application/ld+json">', i + 10)) + len('</script>')
ld = json.loads(s[i:j].split('<script type="application/ld+json">')[1].split('</script>')[0])
ld['description'] = 'Escritório de advocacia com atuação em Direito Bancário para empresas: revisão de contratos bancários e renegociação de capital de giro, empréstimos e Pronampe.'
ld['knowsAbout'] = ['Direito Bancário', 'Revisão de contratos bancários', 'Capital de giro', 'Renegociação de dívidas', 'Alongamento de dívidas', 'Pronampe', 'Empréstimos']
faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}
s = s[:i] + '<script type="application/ld+json">\n' + json.dumps(ld, ensure_ascii=False) + '\n</script>\n<script type="application/ld+json">\n' + json.dumps(faq, ensure_ascii=False) + '\n</script>' + s[j:]

r('data-site="francisco-ramos-criminal" data-area="Direito Criminal"', 'data-site="francisco-ramos-bancario" data-area="Direito Bancário"')

# ---------- hero ----------
sec('<!-- 01 HERO -->', '<!-- 02 SITUAÇÕES -->', f'''<!-- 01 HERO -->
<section id="topo" class="hero" aria-labelledby="h1">
  <div class="orb a"></div><div class="orb b"></div><div class="lines"></div><div class="grain"></div>
  <div class="wrap hero-grid">
    <div>
      <span class="hero-tag rv"><b><svg width="12" height="12"><use href="#i-pin"/></svg>Limeira/SP</b>Direito Bancário para empresas e empresários</span>
      <h1 id="h1" data-split>Dívidas bancárias da empresa <span class="hl">analisadas com técnica.</span></h1>
      <p class="lead rv" style="--dl:.35s">Revisão de contratos bancários e renegociação de capital de giro, empréstimos e Pronampe para empresas de Limeira e região.</p>
      <div class="hero-cta rv" style="--dl:.5s">
        <a class="btn mag" href="#contato" data-servico="Hero">{WA}Falar com um advogado</a>
        <a class="link" href="#atuacao">Ver áreas de atuação <span class="ar"><svg width="16" height="16"><use href="#i-arrow"/></svg></span></a>
      </div>
      <div class="hero-meta rv" style="--dl:.65s">
        <span class="chip"><svg width="16" height="16"><use href="#i-pin"/></svg>Limeira · Piracicaba · Iracemápolis · Cordeirópolis</span>
        <span class="chip"><svg width="16" height="16"><use href="#i-lock"/></svg>Atendimento sigiloso</span>
      </div>
    </div>
    <div class="hero-media">
      <figure class="hero-photo" data-io>
        <img src="/assets/img/bnc-hero-880.webp" srcset="/assets/img/bnc-hero-560.webp 560w, /assets/img/bnc-hero-880.webp 880w" sizes="(max-width: 980px) 90vw, 520px" width="880" height="1100" alt="Advogado analisando um contrato bancário com um empresário" fetchpriority="high" decoding="async">
        <figcaption class="hero-photo-cap"><b>Contrato por contrato, com análise técnica.</b><svg viewBox="40 0 190 172" aria-hidden="true" style="filter:brightness(0) invert(1)"><use href="#logo-art"/></svg></figcaption>
      </figure>
      <div class="float f1 rv" style="--dl:.9s"><span class="fi"><svg width="20" height="20"><use href="#i-doc"/></svg></span><span><b>Revisão contratual</b>Juros, tarifas e encargos</span></div>
      <div class="float f2 rv" style="--dl:1.1s"><span class="fi"><svg width="20" height="20"><use href="#i-path"/></svg></span><span><b>Capital de giro e Pronampe</b>Renegociação e prazos</span></div>
    </div>
  </div>
  <div class="marquee" aria-hidden="true"><div class="track">
    <span>Revisão contratual<i></i>Capital de giro<i></i>Pronampe<i></i>Empréstimos<i></i>Renegociação de dívidas<i></i>Alongamento de prazos<i></i>Juros e encargos<i></i>Tarifas bancárias<i></i></span>
    <span>Revisão contratual<i></i>Capital de giro<i></i>Pronampe<i></i>Empréstimos<i></i>Renegociação de dívidas<i></i>Alongamento de prazos<i></i>Juros e encargos<i></i>Tarifas bancárias<i></i></span>
  </div></div>
</section>

''')

# ---------- situações ----------
def item(href, icon, t, d, dl):
    st = f' style="--dl:{dl}s"' if dl else ''
    return f'      <li class="sit-item rv"{st}><a href="{href}"><span class="n"><svg width="22" height="22"><use href="#{icon}"/></svg></span><span><strong>{t}</strong><span class="d">{d}</span></span><span class="go"><svg width="18" height="18"><use href="#i-arrow"/></svg></span></a></li>\n'
items = ''.join([
  item('#area-prolongamento', 'i-clock', 'As parcelas do capital de giro estão pesando no caixa da empresa?', 'Análise do contrato e das possibilidades de renegociação.', 0),
  item('#area-revisao', 'i-search', 'Tem dúvidas sobre juros, tarifas ou encargos cobrados no contrato?', 'Revisão das cláusulas e dos valores cobrados.', .06),
  item('#area-pronampe', 'i-doc', 'A empresa tem um contrato do Pronampe e precisa de mais prazo?', 'Análise das regras do programa e do contrato.', .12),
  item('#area-prolongamento', 'i-users', 'Fez empréstimos pessoais para cobrir despesas da empresa?', 'Organização das dívidas e análise de cada contrato.', .18),
  item('#area-revisao', 'i-scale', 'Recebeu uma cobrança ou proposta de acordo do banco?', 'Orientação antes de assinar qualquer novo acordo.', .24),
])
sec('<!-- 02 SITUAÇÕES -->', '<!-- 03 ÁREAS -->', f'''<!-- 02 SITUAÇÕES -->
<section id="situacoes" class="sit" aria-labelledby="sit-t">
  <div class="wrap sit-grid">
    <div class="sit-head">
      <span class="kicker rv">Situações comuns de empresários</span>
      <h2 id="sit-t" class="h2" data-split>Você chegou aqui por <span class="hl">uma destas situações?</span></h2>
      <p class="lead rv">Identifique o caso da sua empresa e veja como o escritório pode ajudar.</p>
      <figure class="sit-photo rv"><img src="/assets/img/bnc-sit-560.webp" srcset="/assets/img/bnc-sit-560.webp 560w, /assets/img/bnc-sit-1000.webp 1000w" sizes="(max-width: 1080px) 92vw, 480px" width="1000" height="800" alt="Empresário analisando extratos e contratos de empréstimo em sua loja" loading="lazy" decoding="async" data-par="0.08">
        <figcaption class="note"><svg width="22" height="22" style="flex:none;color:var(--gold-2)"><use href="#i-doc"/></svg><span><b>As parcelas apertaram o caixa?</b> O primeiro passo é entender o contrato.</span></figcaption>
      </figure>
    </div>
    <ol class="sit-list">
{items}    </ol>
  </div>
</section>

''')

# ---------- áreas ----------
sec('<!-- 03 ÁREAS -->', '<!-- 04 DEFESA TÉCNICA -->', f'''<!-- 03 ÁREAS -->
<section id="atuacao" class="areas" aria-labelledby="areas-t">
  <div class="wrap">
    <div class="areas-head">
      <div style="display:flex;flex-direction:column;gap:18px;max-width:680px">
        <span class="kicker rv">Áreas de atuação</span>
        <h2 id="areas-t" class="h2" data-split>Três frentes para <span class="hl">reorganizar as dívidas</span> da empresa.</h2>
      </div>
    </div>
    <div class="stack">
      <article id="area-revisao" class="card card-a" aria-labelledby="a-t" data-io>
        <div class="body">
          <span class="tag"><svg width="14" height="14"><use href="#i-search"/></svg>Frente 01 · Revisão contratual</span>
          <h3 id="a-t">Revisão de contratos bancários</h3>
          <p>Leitura técnica do contrato para verificar se juros, tarifas, encargos e a forma de cálculo seguem o que foi contratado e o que a lei permite.</p>
          <ul class="checks">
            <li>{CHK}Análise dos juros remuneratórios e de mora</li>
            <li>{CHK}Verificação de tarifas e encargos cobrados</li>
            <li>{CHK}Conferência da forma de cálculo das parcelas</li>
            <li>{CHK}Cálculo revisional, quando cabível</li>
          </ul>
          <div class="foot"><a class="btn mag" href="#contato" data-servico="Revisão contratual">{WA}Solicitar análise</a></div>
        </div>
        <div class="media">
          <img src="/assets/img/bnc-revisao-820.webp" srcset="/assets/img/bnc-revisao-560.webp 560w, /assets/img/bnc-revisao-820.webp 820w" sizes="(max-width: 1080px) 92vw, 560px" width="820" height="1025" alt="Contrato bancário sendo analisado com calculadora sobre a mesa" loading="lazy" decoding="async">
          <ol class="timeline" aria-label="Etapas da análise de um contrato bancário">
            <li style="--i:0"><span class="k">1</span><span><b>Envio dos documentos</b>Contratos, extratos e demonstrativos das parcelas.</span></li>
            <li style="--i:1"><span class="k">2</span><span><b>Análise técnica</b>Leitura das cláusulas e conferência dos valores.</span></li>
            <li style="--i:2"><span class="k">3</span><span><b>Orientação</b>Caminhos possíveis, explicados com clareza.</span></li>
          </ol>
        </div>
      </article>

      <article id="area-prolongamento" class="card card-b" aria-labelledby="b-t" data-io>
        <div class="body">
          <span class="tag"><svg width="14" height="14"><use href="#i-clock"/></svg>Frente 02</span>
          <h3 id="b-t">Capital de giro e empréstimos: renegociação e prazos</h3>
          <p>Para empresas e empresários com parcelas que já não cabem no caixa: análise dos contratos e das possibilidades de renegociar prazos e condições com a instituição financeira.</p>
          <p class="quote">Renegociar com orientação jurídica é diferente de aceitar a primeira proposta do banco.</p>
          <ul class="checks">
            <li>{CHK}Contratos de capital de giro</li>
            <li>{CHK}Empréstimos pessoais usados na atividade da empresa</li>
            <li>{CHK}Apoio na renegociação e no alongamento de prazos</li>
          </ul>
          <div class="foot"><a class="btn mag" href="#contato" data-servico="Capital de giro e empréstimos">{WA}Falar com um advogado</a></div>
        </div>
        <div class="media">
          <img src="/assets/img/bnc-giro-820.webp" srcset="/assets/img/bnc-giro-560.webp 560w, /assets/img/bnc-giro-820.webp 820w" sizes="(max-width: 1080px) 92vw, 560px" width="820" height="1025" alt="Empresário no estoque da sua empresa analisando números em um tablet" loading="lazy" decoding="async">
          <span class="stamp"><svg width="16" height="16"><use href="#i-search"/></svg>Análise antes de renegociar</span>
        </div>
      </article>

      <article id="area-pronampe" class="card card-c" aria-labelledby="c-t" data-io>
        <div class="body">
          <span class="tag"><svg width="14" height="14"><use href="#i-path"/></svg>Frente 03</span>
          <h3 id="c-t">Pronampe: análise do contrato e das condições</h3>
          <p>Para micro e pequenas empresas com operações do Pronampe: análise do contrato, das regras do programa e das possibilidades de renegociação e prorrogação junto à instituição financeira.</p>
          <div class="pills"><span>Micro e pequenas empresas</span><span>Prorrogação de parcelas</span><span>Renegociação de condições</span><span>Garantia do FGO</span></div>
          <p class="caveat"><svg width="18" height="18" style="flex:none;margin-top:2px"><use href="#i-shield"/></svg>Cada renegociação depende das regras do programa, do contrato e da análise da instituição financeira.</p>
          <div class="foot"><a class="btn mag" href="#contato" data-servico="Pronampe">{WA}Entrar em contato</a></div>
        </div>
        <div class="media">
          <img src="/assets/img/bnc-pronampe-820.webp" srcset="/assets/img/bnc-pronampe-560.webp 560w, /assets/img/bnc-pronampe-820.webp 820w" sizes="(max-width: 1080px) 92vw, 560px" width="820" height="1025" alt="Dona de uma pequena padaria revisando as contas da empresa" loading="lazy" decoding="async">
          <span class="stamp"><svg width="16" height="16"><use href="#i-users"/></svg>Para micro e pequenas empresas</span>
        </div>
      </article>
    </div>

    <div class="facts">
      <div class="band rv">
        <p class="band-t">Cada contrato tem um caminho jurídico próprio.</p>
        <div class="band-r">
          <p>O primeiro passo é entender o que foi contratado. Fale com o escritório e receba orientação sobre as possibilidades da sua empresa.</p>
          <a class="btn mag" href="#contato" data-servico="Orientação geral">{WA}Falar com um advogado</a>
        </div>
      </div>
    </div>
  </div>
</section>

''')

# ---------- defesa técnica ----------
r('<span class="kicker rv">A importância da defesa técnica</span>', '<span class="kicker rv">Por que buscar orientação jurídica</span>')
r('<h2 id="def-t" class="h2" data-split>O acompanhamento jurídico vale mais <span class="hl">quando começa cedo.</span></h2>',
  '<h2 id="def-t" class="h2" data-split>Antes de assinar um novo acordo, <span class="hl">entenda o contrato atual.</span></h2>')
r('<p class="lead rv">Desde o início de uma investigação ou prisão, o advogado ajuda a garantir que o procedimento siga a lei.</p>',
  '<p class="lead rv">A análise técnica mostra o que está sendo cobrado e ajuda a empresa a negociar com informação.</p>')
r('<h3>Direitos e garantias individuais</h3><p>Respeito aos direitos da pessoa investigada ou presa em cada ato.</p>',
  '<h3>Leitura técnica do contrato</h3><p>Cláusulas, taxas e encargos analisados um a um.</p>')
r('<h3>Análise dos elementos do caso</h3><p>Leitura atenta dos documentos, das provas e dos fatos.</p>',
  '<h3>Conferência dos valores</h3><p>Comparação entre o que foi contratado e o que está sendo cobrado.</p>')
r('<h3>Acompanhamento processual</h3><p>Atenção a prazos, audiências e decisões.</p>',
  '<h3>Negociação com informação</h3><p>Propostas do banco avaliadas antes de qualquer assinatura.</p>')

# ---------- sobre / região ----------
r('com atuação em Direito Criminal e atendimento presencial com agendamento. Uma estrutura formada por Francisco Ramos e profissionais parceiros acompanha o cliente e a família em cada fase do caso.',
  'com atuação em Direito Bancário para empresas e empresários e atendimento presencial com agendamento, inclusive com visita à empresa. Uma estrutura formada por Francisco Ramos e profissionais parceiros acompanha o cliente em cada etapa.')
r('<div><b>Sigilo</b>Informações protegidas pelo sigilo profissional.</div>', '<div><b>Sigilo</b>Dados da empresa protegidos pelo sigilo profissional.</div>')
r('<div><b>Clareza</b>Cliente e família informados a cada etapa.</div>', '<div><b>Clareza</b>Cada etapa explicada em linguagem simples.</div>')
r('<div><b>Técnica</b>Condução a partir dos fatos e dos autos.</div>', '<div><b>Técnica</b>Análise a partir dos contratos e dos números.</div>')
r('<p class="lead rv">Atendimento em Limeira e municípios próximos, num raio aproximado de 40 km.</p>',
  '<p class="lead rv">Atendimento em Limeira e municípios próximos, num raio aproximado de 40 km, no escritório ou na sua empresa.</p>')

# ---------- FAQ ----------
qa = ''.join(f'      <details class="rv"{" open" if k == 0 else ""}><summary><h3>{q}</h3><span class="pm" aria-hidden="true"></span></summary><div class="ans"><p>{a}</p></div></details>\n' for k, (q, a) in enumerate(FAQ))
i = s.index('<div class="qa">') + len('<div class="qa">\n'); j = s.index('    </div>\n  </div>\n</section>', i)
s = s[:i] + qa + s[j:]

# ---------- conversão / rodapé ----------
r('<h2 id="conv-t" class="h2" data-split>Precisa de orientação em uma <span class="hl">situação criminal?</span></h2>',
  '<h2 id="conv-t" class="h2" data-split>Precisa de orientação sobre as <span class="hl">dívidas bancárias da empresa?</span></h2>')
r('para apresentar sua situação e receber orientação sobre os caminhos jurídicos possíveis.',
  'para apresentar a situação da sua empresa e receber orientação sobre os caminhos jurídicos possíveis.')
r('Escritório de advocacia com atuação em Direito Criminal. Limeira, São Paulo.',
  'Escritório de advocacia com atuação em Direito Bancário para empresas. Limeira, São Paulo.')

for bad in ['criminal', 'Criminal', 'flagrante', 'custódia', 'inquérito', 'pena']:
    hits = [m.start() for m in re.finditer(bad, s)]
    if hits: print('ATENÇÃO', bad, len(hits), s[hits[0]-60:hits[0]+40].replace('\n', ' '))
open('src/bancario.template.html', 'w').write(s)
print('ok', len(s))
