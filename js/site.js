/* GERMAX — menu do celular e formulário de cotação.
   O formulário não envia dados para servidor: monta a mensagem e abre o WhatsApp da GERMAX. */
{
  const WHATSAPP = '5566984261760';
  const EMAIL = 'germaxcorretora@outlook.com';

  /* Menu no celular */
  const botao = document.querySelector('.menu-btn');
  const menu = document.getElementById('menu');
  if (botao && menu) {
    const fechar = () => { botao.setAttribute('aria-expanded', 'false'); menu.classList.remove('aberto'); };
    botao.addEventListener('click', () => {
      const aberto = botao.getAttribute('aria-expanded') === 'true';
      botao.setAttribute('aria-expanded', String(!aberto));
      menu.classList.toggle('aberto', !aberto);
    });
    document.addEventListener('keydown', e => {
      if (e.key === 'Escape' && botao.getAttribute('aria-expanded') === 'true') { fechar(); botao.focus(); }
    });
    menu.addEventListener('click', e => { if (e.target.closest('a')) fechar(); });
  }

  /* Cabeçalho: logo grande no topo, compacta ao rolar (só no desktop, onde o cabeçalho é fixo) */
  const topo = document.querySelector('.topo');
  if (topo) {
    /* Limiares diferentes para compactar e expandir. Com um limiar só, a mudança de altura
       do cabeçalho deslocava a rolagem, cruzava o limiar de novo e o cabeçalho ficava piscando. */
    let compacto = false;
    const ajustar = () => {
      const y = window.scrollY;
      if (!compacto && y > 160) compacto = true;
      else if (compacto && y < 24) compacto = false;
      else return;
      topo.classList.toggle('compacto', compacto);
    };
    ajustar();
    window.addEventListener('scroll', ajustar, { passive: true });
  }

  /* Aviso de cookies (LGPD): a escolha fica salva no navegador e pode ser revista no rodapé */
  const banner = document.getElementById('cookies-banner');
  if (banner) {
    const CHAVE = 'germax-cookies-v1';
    const ler = () => { try { return JSON.parse(localStorage.getItem(CHAVE)); } catch (e) { return null; } };
    const salvar = v => { try { localStorage.setItem(CHAVE, JSON.stringify(v)); } catch (e) { /* navegador sem armazenamento */ } };
    let analiseAtiva = false;
    const carregarAnalise = () => {
      if (analiseAtiva) return;
      analiseAtiva = true;
      /* Coloque aqui o script da ferramenta de análise (ex.: Google Analytics).
         Ele só roda depois que a pessoa clica em "Aceitar todos". */
    };
    const raiz = document.documentElement;
    // No celular o balão ocupa a largura toda, então o WhatsApp, o mascote e o fim da página sobem para não ficar por baixo.
    // A partir de 700 px ele fica pequeno no centro e não encosta em nada: não precisa reservar espaço.
    const balaoLargo = window.matchMedia('(min-width: 700px)');
    const espaco = () => raiz.style.setProperty('--cookies-h', banner.hidden || balaoLargo.matches ? '0px' : (banner.offsetHeight + 12) + 'px');
    balaoLargo.addEventListener('change', espaco);
    const roBanner = new ResizeObserver(espaco);
    roBanner.observe(banner);
    const mostrar = () => { banner.hidden = false; espaco(); };
    const esconder = () => { banner.hidden = true; espaco(); };

    const atual = ler();
    if (!atual) mostrar();
    else if (atual.analise) carregarAnalise();

    document.addEventListener('click', e => {
      const b = e.target.closest('[data-cookies]');
      if (!b) return;
      if (b.dataset.cookies === 'abrir') { mostrar(); banner.querySelector('button').focus(); return; }
      const aceitou = b.dataset.cookies === 'aceitar';
      salvar({ analise: aceitou, data: new Date().toISOString() });
      esconder();
      if (aceitou) carregarAnalise();
      else if (analiseAtiva) location.reload(); /* recusou depois de aceitar: recarrega sem a análise */
    });
  }

  /* Carrossel da abertura: troca a foto a cada 3 s, sem controles visíveis.
     Não se move com "reduzir movimento" ativo e pausa quando a aba fica oculta. */
  const carrossel = document.querySelector('[data-carrossel]');
  if (carrossel) {
    const fotos = Array.from(carrossel.querySelectorAll('img'));
    const reduzir = window.matchMedia('(prefers-reduced-motion: reduce)');
    let atual = 0;
    let relogio = null;
    const mostrar = n => {
      fotos[atual].classList.remove('ativo');
      atual = n % fotos.length;
      fotos[atual].classList.add('ativo');
    };
    const parar = () => { clearInterval(relogio); relogio = null; };
    const iniciar = () => {
      parar();
      if (reduzir.matches || document.hidden || fotos.length < 2) return;
      relogio = setInterval(() => mostrar(atual + 1), 3000);
    };
    if (reduzir.addEventListener) reduzir.addEventListener('change', () => { if (reduzir.matches) mostrar(0); iniciar(); });
    document.addEventListener('visibilitychange', iniciar);
    iniciar();
  }

  /* Modo escuro: segue o sistema até a pessoa escolher; a escolha fica salva no navegador */
  const temaBtn = document.querySelector('[data-tema-btn]');
  if (temaBtn) {
    const raizTema = document.documentElement;
    const sistemaEscuro = window.matchMedia('(prefers-color-scheme: dark)');
    const estaEscuro = () => raizTema.dataset.tema ? raizTema.dataset.tema === 'escuro' : sistemaEscuro.matches;
    const atualizarBotao = () => {
      const escuro = estaEscuro();
      temaBtn.setAttribute('aria-pressed', String(escuro));
      temaBtn.querySelector('.tema-txt').textContent = escuro ? 'Modo claro' : 'Modo escuro';
      temaBtn.setAttribute('aria-label', escuro ? 'Ativar modo claro' : 'Ativar modo escuro');
    };
    temaBtn.addEventListener('click', () => {
      const novo = estaEscuro() ? 'claro' : 'escuro';
      raizTema.dataset.tema = novo;
      try { localStorage.setItem('germax-tema', novo); } catch (e) { /* navegador sem armazenamento */ }
      atualizarBotao();
    });
    if (sistemaEscuro.addEventListener) sistemaEscuro.addEventListener('change', atualizarBotao);
    atualizarBotao();
  }

  /* Luz que acompanha o mouse nos cartões e dentro dos botões (só com mouse e sem "reduzir movimento").
     Cartões ganham brilho na superfície e contorno aceso; botões ganham só o brilho por dentro. */
  if (window.matchMedia('(hover: hover) and (pointer: fine)').matches &&
      !window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
    const raiz = document.documentElement;
    raiz.classList.add('luz-on');
    const CAIXAS = '.card, .passos.cartoes > li, .contato-cartao, .resp-card, .form, .op-caixa';
    const BOTOES = '.btn:not(.wa-flutuante), .filtro-btn';
    document.querySelectorAll(CAIXAS).forEach(el => el.classList.add('luz-alvo', 'luz-borda'));
    document.querySelectorAll(BOTOES).forEach(el => el.classList.add('luz-alvo', 'luz-botao'));
    let alvos = [...document.querySelectorAll('.luz-alvo')];
    let x = -999, y = -999, pendente = false;
    const mover = () => {
      // posição do mouse dentro de cada elemento; só os que estão na tela são atualizados
      for (const el of alvos) {
        const r = el.getBoundingClientRect();
        if (r.bottom < -300 || r.top > innerHeight + 300 || r.width === 0) continue;
        el.style.setProperty('--cx', (x - r.left) + 'px'); el.style.setProperty('--cy', (y - r.top) + 'px');
      }
      pendente = false;
    };
    const pedir = () => { if (!pendente) { pendente = true; requestAnimationFrame(mover); } };
    document.addEventListener('pointermove', e => { if (e.pointerType !== 'mouse') return; x = e.clientX; y = e.clientY; pedir(); }, { passive: true });
    const apagar = () => { x = -999; y = -999; pedir(); };
    window.addEventListener('scroll', pedir, { passive: true });
    raiz.addEventListener('mouseleave', apagar);
    window.addEventListener('blur', apagar);
  }

  /* Mascote (Max, o falcão): mostra uma dica uma vez por visita, depois de alguns segundos.
     Só abre sozinho com o aviso de cookies fechado; some sozinho depois de 15 s se ninguém interagir. */
  const mascoteEl = document.querySelector('[data-mascote]');
  if (mascoteEl) {
    const CHAVE_OCULTO = 'germax-mascote-oculto';
    const lerOculto = () => { try { return Number(localStorage.getItem(CHAVE_OCULTO) || 0) > Date.now(); } catch (e) { return false; } };
    const sessao = (k, v) => { try { if (v === undefined) return sessionStorage.getItem(k); sessionStorage.setItem(k, v); } catch (e) { return null; } };
    const botaoVoltar = document.querySelector('[data-mascote-voltar]');
    const mostrarVoltar = v => { if (botaoVoltar) botaoVoltar.closest('li').hidden = !v; };
    const reduzirMovimento = () => window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    {
      const balao = mascoteEl.querySelector('.mascote-balao');
      const botaoMascote = mascoteEl.querySelector('.mascote-btn');
      let fecharAuto = null;
      let animacao = null;
      const abrir = automatico => {
        balao.hidden = false;
        botaoMascote.setAttribute('aria-expanded', 'true');
        botaoMascote.setAttribute('aria-label', 'Max, o falcão da GERMAX: fechar dica');
        mascoteEl.classList.add('falando');
        sessao('germax-mascote-visto', '1');
        clearTimeout(fecharAuto);
        if (automatico) fecharAuto = setTimeout(() => { if (!mascoteEl.matches(':hover, :focus-within')) fechar(); }, 15000);
      };
      const fechar = () => {
        balao.hidden = true;
        botaoMascote.setAttribute('aria-expanded', 'false');
        botaoMascote.setAttribute('aria-label', 'Max, o falcão da GERMAX: abrir dica');
        mascoteEl.classList.remove('falando');
        clearTimeout(fecharAuto);
      };
      botaoMascote.addEventListener('click', () => (balao.hidden ? abrir(false) : fechar()));
      mascoteEl.querySelector('[data-mascote-fechar]').addEventListener('click', () => { fechar(); botaoMascote.focus(); });
      mascoteEl.querySelector('[data-mascote-esconder]').addEventListener('click', () => {
        try { localStorage.setItem(CHAVE_OCULTO, String(Date.now() + 7 * 24 * 3600 * 1000)); } catch (e) { /* sem armazenamento */ }
        fechar();
        clearTimeout(animacao);
        mascoteEl.classList.remove('chegando');
        mostrarVoltar(true);
        const sumir = () => { mascoteEl.hidden = true; mascoteEl.classList.remove('voando', 'falando'); };
        // Com "reduzir movimento" ativo, some na hora; senão, o Max sai voando
        if (reduzirMovimento()) { sumir(); return; }
        mascoteEl.classList.add('falando', 'voando');
        animacao = setTimeout(sumir, 4100);
      });
      // "Mostrar o Max de novo" (rodapé): ele volta voando, pousa no galho e dá um oi
      if (botaoVoltar) botaoVoltar.addEventListener('click', () => {
        try { localStorage.removeItem(CHAVE_OCULTO); } catch (e) { /* sem armazenamento */ }
        clearTimeout(animacao);
        mostrarVoltar(false);
        mascoteEl.classList.remove('voando');
        mascoteEl.hidden = false;
        const pousou = () => { mascoteEl.classList.remove('chegando'); abrir(true); botaoMascote.focus({ preventScroll: true }); };
        if (reduzirMovimento()) { pousou(); return; }
        void mascoteEl.offsetWidth; // reinicia a animação se ela já tiver rodado
        mascoteEl.classList.add('falando', 'chegando');
        animacao = setTimeout(pousou, 3700);
      });
      document.addEventListener('keydown', e => { if (e.key === 'Escape' && !balao.hidden) { fechar(); } });
      if (lerOculto()) {
        mascoteEl.hidden = true;
        mostrarVoltar(true);
      } else if (!sessao('germax-mascote-visto')) {
        const tentar = () => {
          const aviso = document.getElementById('cookies-banner');
          if (aviso && !aviso.hidden) { setTimeout(tentar, 3000); return; }
          const celular = window.matchMedia('(max-width: 959px)').matches;
          if (celular && document.documentElement.classList.contains('abertura-visivel')) { setTimeout(tentar, 2000); return; }
          if (balao.hidden) abrir(true);
        };
        setTimeout(tentar, 6000);
      }
    }
  }

  /* Rodapé: no celular os grupos de links começam fechados; no computador ficam sempre abertos */
  const grupos = document.querySelectorAll('.rod-grupo');
  if (grupos.length) {
    const largo = window.matchMedia('(min-width: 640px)');
    const ajustarGrupos = () => grupos.forEach(g => { g.open = largo.matches; });
    ajustarGrupos();
    if (largo.addEventListener) largo.addEventListener('change', ajustarGrupos);
  }

  /* Atalho flutuante do WhatsApp: escondido enquanto a abertura da página está visível,
     porque ela já tem o botão "Falar no WhatsApp" (evita botão duplicado e sobreposto) */
  const atalhoWa = document.querySelector('.wa-flutuante');
  const abertura = document.querySelector('.abertura-cheia, main > .abertura');
  if (atalhoWa && abertura && 'IntersectionObserver' in window) {
    const obsAbertura = new IntersectionObserver(([e]) => {
      const visivel = e.isIntersecting;
      atalhoWa.classList.toggle('oculto', visivel);
      if (visivel) atalhoWa.setAttribute('tabindex', '-1'); else atalhoWa.removeAttribute('tabindex');
      document.documentElement.classList.toggle('abertura-visivel', visivel);
    }, { threshold: 0.25 });
    obsAbertura.observe(abertura);
  }

  /* Filtro dos cartões de seguro: Todos / Para você / Para sua empresa e o campo */
  const botoesFiltro = document.querySelectorAll('[data-filtro]');
  if (botoesFiltro.length) {
    const cartoes = document.querySelectorAll('#lista-seguros .card');
    botoesFiltro.forEach(b => b.addEventListener('click', () => {
      const f = b.dataset.filtro;
      botoesFiltro.forEach(x => x.setAttribute('aria-pressed', String(x === b)));
      cartoes.forEach(c => { c.hidden = f !== 'todos' && !c.dataset.publico.split(' ').includes(f); });
    }));
  }

  /* Cotação rápida da página inicial: nome, WhatsApp e seguro; abre o WhatsApp com a mensagem pronta */
  const rapido = document.getElementById('form-rapido');
  if (rapido) {
    const $r = id => document.getElementById(id);
    const regrasR = [
      ['r-nome', el => el.value.trim().length >= 2, 'Informe seu nome.'],
      ['r-whatsapp', el => { const n = el.value.replace(/\D/g, '').length; return n === 10 || n === 11; }, 'Informe um WhatsApp com DDD.'],
      ['r-modalidade', el => el.value !== '', 'Escolha o seguro.'],
      ['r-consentimento', el => el.checked, 'Autorize o contato para continuar.']
    ];
    const telR = $r('r-whatsapp');
    telR.addEventListener('blur', () => {
      const d = telR.value.replace(/\D/g, '');
      if (d.length === 10 || d.length === 11) telR.value = '(' + d.slice(0, 2) + ') ' + d.slice(2, d.length - 4) + '-' + d.slice(-4);
    });
    rapido.addEventListener('submit', e => {
      e.preventDefault();
      let primeiro = null;
      for (const [id, ok, msg] of regrasR) {
        const el = $r(id), cx = $r(id + '-erro'), valido = ok(el);
        el.setAttribute('aria-invalid', String(!valido));
        cx.textContent = valido ? '' : msg; cx.hidden = valido;
        if (!valido && !primeiro) primeiro = el;
      }
      if (primeiro) { primeiro.focus(); return; }
      const sel = $r('r-modalidade');
      const texto = 'Olá, gostaria de uma cotação de ' + sel.options[sel.selectedIndex].dataset.cta + '.\n\nNome: ' + $r('r-nome').value.trim() + '\nWhatsApp: ' + $r('r-whatsapp').value.trim();
      const url = 'https://wa.me/' + WHATSAPP + '?text=' + encodeURIComponent(texto);
      const janela = window.open(url, '_blank');
      if (janela) { try { janela.opener = null; } catch (err) { /* sem acesso */ } }
      const st = $r('r-status');
      st.textContent = '';
      const aviso = document.createTextNode('Mensagem pronta no WhatsApp. Se não abriu, ');
      const link = document.createElement('a'); link.href = url; link.rel = 'noopener'; link.target = '_blank'; link.textContent = 'toque aqui';
      st.append(aviso, link, document.createTextNode('.'));
    });
  }

  const ano = document.getElementById('ano');
  if (ano) ano.textContent = String(new Date().getFullYear());

  /* Formulário de cotação */
  const form = document.getElementById('form-cotacao');
  if (form) {
    const nomes = {
      automovel: 'seguro de automóvel',
      motocicleta: 'seguro de motocicleta',
      vida: 'seguro de vida',
      residencial: 'seguro residencial',
      empresarial: 'seguro empresarial',
      saude: 'plano ou seguro saúde',
      rural: 'seguro rural / agronegócio',
      outros: 'outro tipo de seguro'
    };
    const $ = id => document.getElementById(id);
    const selecao = $('modalidade');
    const grade = form.querySelector('.grade-seguros');
    const radios = form.querySelectorAll('input[name="modalidade-opcao"]');

    /* Blocos de seguro (botões com ícone) espelham o select escondido, que é o que o formulário valida */
    const sincronizarBlocos = () => radios.forEach(r => { r.checked = r.value === selecao.value; });
    radios.forEach(r => r.addEventListener('change', () => {
      selecao.value = r.value;
      selecao.dispatchEvent(new Event('change'));
      atualizarPrevia();
    }));

    /* Prévia ao vivo da mensagem que vai para o WhatsApp */
    const montarTexto = () => {
      const v = id => $(id).value.trim();
      const linhas = ['Olá, gostaria de uma cotação de ' + (nomes[v('modalidade')] || 'seguro') + '.'];
      const dados = [];
      if (v('nome')) dados.push('Nome: ' + v('nome'));
      if (v('whatsapp')) dados.push('WhatsApp: ' + v('whatsapp'));
      if (v('email')) dados.push('E-mail: ' + v('email'));
      if (v('cidade')) dados.push('Cidade/UF: ' + v('cidade'));
      if (v('mensagem')) dados.push('Mensagem: ' + v('mensagem'));
      if (dados.length) linhas.push('', ...dados);
      return linhas.join('\n');
    };
    const zap = $('zap-texto');
    const atualizarPrevia = () => { if (zap) zap.textContent = montarTexto(); };
    form.addEventListener('input', atualizarPrevia);

    /* Pré-seleciona a modalidade vinda do botão "Quero cotar..." (cotacao.html#automovel) */
    const aplicarHash = () => {
      const h = decodeURIComponent(location.hash.slice(1));
      if (Object.prototype.hasOwnProperty.call(nomes, h)) { selecao.value = h; sincronizarBlocos(); }
    };
    aplicarHash();
    atualizarPrevia();
    window.addEventListener('hashchange', () => { aplicarHash(); atualizarPrevia(); });

    /* Formata o WhatsApp ao sair do campo, sem atrapalhar a digitação */
    const tel = $('whatsapp');
    tel.addEventListener('blur', () => {
      const d = tel.value.replace(/\D/g, '');
      if (d.length === 10 || d.length === 11) {
        tel.value = '(' + d.slice(0, 2) + ') ' + d.slice(2, d.length - 4) + '-' + d.slice(-4);
      }
    });

    const regras = [
      ['nome', el => el.value.trim().length >= 2, 'Informe seu nome.'],
      ['whatsapp', el => { const n = el.value.replace(/\D/g, '').length; return n === 10 || n === 11; }, 'Informe um WhatsApp com DDD, por exemplo (66) 99999-0000.'],
      ['email', el => /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(el.value.trim()), 'Informe um e-mail válido, por exemplo nome@email.com.'],
      ['modalidade', el => el.value !== '', 'Escolha o seguro de interesse.'],
      ['cidade', el => el.value.trim().length >= 2, 'Informe sua cidade e estado.'],
      ['consentimento', el => el.checked, 'Para continuar, autorize o contato da GERMAX.']
    ];

    const validar = () => {
      const erros = [];
      for (const [id, ok, msg] of regras) {
        const el = $(id);
        const caixa = $(id + '-erro');
        const valido = ok(el);
        el.setAttribute('aria-invalid', String(!valido));
        caixa.textContent = valido ? '' : msg;
        caixa.hidden = valido;
        if (!valido) erros.push([id, msg]);
      }
      return erros;
    };

    /* Revalida o campo quando a pessoa corrige */
    for (const [id] of regras) {
      const el = $(id);
      el.addEventListener('change', () => { if (el.getAttribute('aria-invalid') === 'true') validar(); });
    }

    const resumo = $('resumo-erros');
    const lista = $('resumo-lista');
    resumo.addEventListener('click', e => {
      const a = e.target.closest('a[data-campo]');
      if (!a) return;
      e.preventDefault();
      if (a.dataset.campo === 'modalidade' && radios.length && grade.offsetParent) {
        (form.querySelector('input[name="modalidade-opcao"]:checked') || radios[0]).focus();
      } else {
        $(a.dataset.campo).focus();
      }
    });

    const sucesso = $('sucesso');
    const previa = $('msg-previa');
    const status = $('status-copia');
    let texto = '';

    form.addEventListener('submit', e => {
      e.preventDefault();
      const erros = validar();
      if (erros.length) {
        lista.textContent = '';
        for (const [id, msg] of erros) {
          const li = document.createElement('li');
          const a = document.createElement('a');
          a.href = '#' + id;
          a.dataset.campo = id;
          a.textContent = msg;
          li.appendChild(a);
          lista.appendChild(li);
        }
        $('resumo-titulo').textContent = erros.length === 1 ? 'Confira 1 campo:' : 'Confira ' + erros.length + ' campos:';
        resumo.hidden = false;
        resumo.focus();
        return;
      }
      resumo.hidden = true;
      const v = id => $(id).value.trim();
      const linhas = ['Olá, gostaria de uma cotação de ' + nomes[v('modalidade')] + '.', '', 'Nome: ' + v('nome'), 'WhatsApp: ' + v('whatsapp')];
      linhas.push('E-mail: ' + v('email'));
      linhas.push('Cidade/UF: ' + v('cidade'));
      if (v('mensagem')) linhas.push('Mensagem: ' + v('mensagem'));
      texto = linhas.join('\n');
      previa.textContent = texto;
      const urlWhats = 'https://wa.me/' + WHATSAPP + '?text=' + encodeURIComponent(texto);
      $('abrir-wa').href = urlWhats;
      $('abrir-email').href = 'mailto:' + EMAIL + '?subject=' + encodeURIComponent('Cotação de ' + nomes[v('modalidade')]) + '&body=' + encodeURIComponent(texto);
      status.textContent = '';
      form.hidden = true;
      sucesso.hidden = false;
      $('sucesso-titulo').focus();
      /* Abre o WhatsApp com a mensagem pronta; se o navegador bloquear, o botão "Abrir WhatsApp" fica na tela */
      const janela = window.open(urlWhats, '_blank');
      if (janela) { try { janela.opener = null; } catch (err) { /* sem acesso à aba */ } }
    });

    $('editar').addEventListener('click', () => {
      sucesso.hidden = true;
      form.hidden = false;
      $('nome').focus();
    });

    $('copiar').addEventListener('click', async () => {
      try {
        await navigator.clipboard.writeText(texto);
        status.textContent = 'Mensagem copiada.';
      } catch (err) {
        status.textContent = 'Não foi possível copiar. Selecione o texto acima e copie manualmente.';
      }
    });
  }
}
