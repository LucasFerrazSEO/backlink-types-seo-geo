[English](README.md) · **Português (Brasil)** · [Español](README.es.md)

# backlink-types-seo-geo

[![Content: CC BY 4.0](https://img.shields.io/badge/Content-CC%20BY%204.0-lightgrey.svg)](LICENSE) [![Code: MIT](https://img.shields.io/badge/Code-MIT-yellow.svg)](LICENSE-CODE) [![validate](https://github.com/LucasFerrazSEO/backlink-types-seo-geo/actions/workflows/validate.yml/badge.svg)](https://github.com/LucasFerrazSEO/backlink-types-seo-geo/actions/workflows/validate.yml)

Guia dos **tipos de backlink** para SEO e Generative Engine Optimization (GEO). Vai além de dofollow, nofollow, sponsored e ugc e classifica 29 tipos, do link editorial ao guest post pago, por uma pergunta que o atributo não responde. **Quem está falando, a própria marca ou alguém independente?** Cada tipo traz a regra, o `rel` adequado, o papel em SEO, o papel em GEO e a fonte.

Criado e mantido por [Lucas Ferraz](https://lucasferraz.com), especialista em SEO e Generative Engine Optimization no Brasil, com conteúdo sob CC BY 4.0 e código sob licença MIT. Para citar, use **Cite this repository** no GitHub (`CITATION.cff`).

## Resposta rápida

- O atributo `rel` informa a relação **comercial ou editorial** do link. Ele não informa se a afirmação sobre a marca é independente.
- Guest post, publieditorial, press release, perfil e diretório são, na maior parte, **autodeclaração publicada em outro endereço**. Ajudam a repetir um fato com consistência e a alcançar leitores. Não provam o fato.
- Em SEO, link pago é permitido quando leva `sponsored` ou `nofollow`. Sem o atributo, viola a política de spam do Google.
- Em GEO, a menção conta mesmo sem link, e a fonte independente é a que corrobora. Nenhum atributo `rel` transforma texto pago em opinião de terceiro.
- Nenhum tipo de link garante posição no Google nem citação por IA.

## Conteúdo

- [Os dois eixos](#os-dois-eixos)
- [Atributos rel](#atributos-rel)
- [Tabela dos tipos](#tabela-dos-tipos)
- [Tipos em detalhe](#tipos-em-detalhe)
- [O que é autodeclaração](#o-que-é-autodeclaração)
- [O que ajuda em SEO e o que ajuda em GEO](#o-que-ajuda-em-seo-e-o-que-ajuda-em-geo)
- [O que os estudos mostram](#o-que-os-estudos-mostram)
- [Checklist antes de aceitar ou publicar um link](#checklist-antes-de-aceitar-ou-publicar-um-link)
- [FAQ](#faq)
- [Método e limitações](#método-e-limitações)
- [Fontes](#fontes)

## Os dois eixos

A maior parte das listas de tipos de backlink usa só o primeiro eixo. Este guia usa os dois.

1. **Atributo do link:** o que o código diz ao buscador (sem atributo, `nofollow`, `sponsored`, `ugc`).
2. **Voz da afirmação:** quem controla o texto em volta do link.

| Voz | Quem controla o texto | Exemplo | O que sustenta |
|---|---|---|---|
| Independente | Um terceiro, sem acordo com a marca | Matéria de imprensa, citação de estudo | A afirmação de que outros reconhecem a marca |
| Combinada | Há pagamento, troca, parceria ou aceite do veículo | Guest post, patrocínio, afiliado | O que a marca diz, com o alcance do veículo |
| Autodeclarada | A própria marca | Perfil, diretório, press release | Fatos básicos e consistentes sobre a marca |
| Fabricada | Alguém que simula as outras três | PBN, link comprado sem atributo | Nada, e cria risco |

## Atributos rel

| Valor | Quando usar | Como o Google trata |
|---|---|---|
| Sem atributo (o "dofollow") | Link que o site recomenda por escolha | Busca e interpreta o link sem ressalva |
| `rel="sponsored"` | Anúncio, publieditorial, patrocínio, afiliado | Dica de que o link é pago. É o valor preferido nesse caso |
| `rel="ugc"` | Comentário, fórum e outro conteúdo de usuário | Dica de que o link veio de um usuário |
| `rel="nofollow"` | Quando os outros valores não servem e o site não quer se associar à página | Dica para não associar os sites. Ainda é aceito em link pago |

- **`dofollow` não existe como valor de `rel`:** é o nome informal do link sem atributo.
- **Os valores podem ser combinados:** `rel="ugc nofollow"` e `rel="ugc sponsored"` são válidos.
- **Desde 2019, os três são dicas:** o Google pode considerar ou desconsiderar o link, em vez de ignorá-lo sempre.
- **Nenhum deles bloqueia indexação:** a página apontada pode ser encontrada por outros caminhos.
- **Imagem com link:** o Google usa o `alt` da imagem como texto âncora.

```html
<!-- Editorial -->
<a href="https://example.com/estudo">estudo sobre prazos de entrega</a>

<!-- Publieditorial, patrocínio, afiliado -->
<a rel="sponsored" href="https://example.com/">Empresa Exemplo</a>

<!-- Comentário de usuário -->
<a rel="ugc nofollow" href="https://example.com/">meu site</a>
```

Base em [G-REL](https://developers.google.com/search/docs/crawling-indexing/qualify-outbound-links), [G-2019](https://developers.google.com/search/blog/2019/09/evolving-nofollow-new-ways-to-identify) e [G-LINKS](https://developers.google.com/search/docs/crawling-indexing/links-crawlable).

## Tabela dos tipos

A coluna de SEO resume a regra do Google quando o tipo é usado do modo descrito. A coluna de GEO é a leitura do autor, explicada em [O que é autodeclaração](#o-que-é-autodeclaração).

<!-- BEGIN:matrix -->
| Tipo | De quem é a voz | `rel` | Em SEO | Em GEO |
|---|---|---|---|---|
| [Link editorial](#editorial-link) | Independente | sem atributo | Pode contar como sinal | Corrobora |
| [Matéria de imprensa (digital PR)](#press-coverage) | Independente | sem atributo | Pode contar como sinal | Corrobora |
| [Análise ou comparativo independente](#independent-review) | Independente | sem atributo | Pode contar como sinal | Corrobora |
| [Citação de dado próprio](#data-citation) | Independente | sem atributo | Pode contar como sinal | Corrobora |
| [Página de recursos com curadoria](#resource-page) | Independente | sem atributo | Pode contar como sinal | Corrobora |
| [Menção sem link](#unlinked-mention) | Independente | não se aplica | Sem link, sem sinal de link | Depende de quem escreveu |
| [Referência na Wikipédia](#wikipedia-reference) | Independente | `nofollow` | Tráfego e descoberta; o atributo é uma dica | Corrobora |
| [Recomendação de usuário real](#community-recommendation) | Independente | `ugc`, `nofollow` | Tráfego e descoberta; o atributo é uma dica | Corrobora |
| [Guest post sem pagamento](#unpaid-guest-post) | Combinada | `nofollow` | Tráfego e descoberta; o atributo é uma dica | Repete o que a marca diz |
| [Guest post pago ou publieditorial](#paid-guest-post) | Combinada | `sponsored` | Tráfego e descoberta; o atributo é uma dica | Repete o que a marca diz |
| [Inserção paga de link (niche edit)](#link-insertion) | Combinada | `sponsored` | Tráfego e descoberta; o atributo é uma dica | Repete o que a marca diz |
| [Link de patrocínio](#sponsorship) | Combinada | `sponsored` | Tráfego e descoberta; o atributo é uma dica | Repete o que a marca diz |
| [Link de afiliado](#affiliate) | Combinada | `sponsored` | Tráfego e descoberta; o atributo é uma dica | Repete o que a marca diz |
| [Influenciador ou produto grátis para análise](#influencer-gift) | Combinada | `sponsored` | Tráfego e descoberta; o atributo é uma dica | Repete o que a marca diz |
| [Link de parceiro, fornecedor ou cliente](#partner-link) | Combinada | depende do acordo | Pode contar como sinal | Depende de quem escreveu |
| [Link de depoimento](#testimonial-link) | Combinada | depende do acordo | Pode contar como sinal | Depende de quem escreveu |
| [Perfil social ou profissional](#social-profile) | Autodeclarada | `nofollow`, `ugc` | Tráfego e descoberta; o atributo é uma dica | Repete o que a marca diz |
| [Diretório ou cadastro de empresa](#business-directory) | Autodeclarada | depende do acordo | Pode contar como sinal | Repete o que a marca diz |
| [Press release distribuído](#press-release) | Autodeclarada | `nofollow` | Tráfego e descoberta; o atributo é uma dica | Repete o que a marca diz |
| [Conteúdo republicado (Medium, LinkedIn)](#republished-content) | Autodeclarada | depende do acordo | Tráfego e descoberta; o atributo é uma dica | Repete o que a marca diz |
| [Repositório, base de dados ou documentação](#repository-documentation) | Autodeclarada | `nofollow` | Tráfego e descoberta; o atributo é uma dica | Repete o que a marca diz |
| [Link entre sites próprios](#own-sites) | Autodeclarada | sem atributo | Pode contar como sinal | Repete o que a marca diz |
| [Crédito no rodapé, tema ou widget](#footer-credit-widget) | Autodeclarada | `nofollow` | Tráfego e descoberta; o atributo é uma dica | Repete o que a marca diz |
| [Comentário ou post em fórum feito pela marca](#own-comment-forum) | Autodeclarada | `ugc`, `nofollow` | Tráfego e descoberta; o atributo é uma dica | Repete o que a marca diz |
| [Troca excessiva de links](#excessive-exchange) | Fabricada | não se aplica | Viola a política de spam | Risco, sem valor de prova |
| [Link comprado sem atributo](#unmarked-paid-link) | Fabricada | não se aplica | Viola a política de spam | Risco, sem valor de prova |
| [Rede privada de blogs (PBN)](#pbn) | Fabricada | não se aplica | Viola a política de spam | Risco, sem valor de prova |
| [Links e menções automatizados](#automated-links) | Fabricada | não se aplica | Viola a política de spam | Risco, sem valor de prova |
| [Link injetado ou oculto](#hacked-link) | Fabricada | não se aplica | Viola a política de spam | Risco, sem valor de prova |
<!-- END:matrix -->

## Tipos em detalhe

### Voz independente

<!-- BEGIN:voice-independent -->
<a id="editorial-link"></a>

#### Link editorial

- **O que é:** Alguém aponta para a página por escolha, sem pagamento, troca ou pedido que condicione o link.
- **Regra:** Não precisa de atributo. Não peça ao autor para trocar o texto âncora por uma palavra-chave.
- **`rel`:** sem atributo.
- **SEO:** Pode contar como sinal. **GEO:** Corrobora.
- **Fontes:** [G-LINKS](https://developers.google.com/search/docs/crawling-indexing/links-crawlable), [G-REL](https://developers.google.com/search/docs/crawling-indexing/qualify-outbound-links), [QRG](https://static.googleusercontent.com/media/guidelines.raterhub.com/en//searchqualityevaluatorguidelines.pdf).

<a id="press-coverage"></a>

#### Matéria de imprensa (digital PR)

- **O que é:** Uma redação decide cobrir a empresa, o dado ou o porta-voz e escreve o texto.
- **Regra:** Enviar sugestão de pauta é legítimo; pagar pela matéria a transforma em publieditorial. Matéria sem link ainda vale como menção.
- **`rel`:** sem atributo.
- **SEO:** Pode contar como sinal. **GEO:** Corrobora.
- **Fontes:** [G-REL](https://developers.google.com/search/docs/crawling-indexing/qualify-outbound-links), [QRG](https://static.googleusercontent.com/media/guidelines.raterhub.com/en//searchqualityevaluatorguidelines.pdf), [EARNED](https://arxiv.org/abs/2509.08919).

<a id="independent-review"></a>

#### Análise ou comparativo independente

- **O que é:** Um terceiro testa ou compara opções e inclui a marca pelos próprios critérios.
- **Regra:** Produto grátis, comissão ou pagamento tira a independência e pede identificação. Ranking no próprio site é autodeclaração.
- **`rel`:** sem atributo.
- **SEO:** Pode contar como sinal. **GEO:** Corrobora.
- **Fontes:** [QRG](https://static.googleusercontent.com/media/guidelines.raterhub.com/en//searchqualityevaluatorguidelines.pdf), [AHREFS-SELF](https://ahrefs.com/blog/self-promotional-content-ai-seo-experiment/).

<a id="data-citation"></a>

#### Citação de dado próprio

- **O que é:** Outro site usa um número, estudo ou base de dados que você publicou e nomeia a fonte.
- **Regra:** Publique método, data e amostra em uma URL estável, para quem cita poder conferir.
- **`rel`:** sem atributo.
- **SEO:** Pode contar como sinal. **GEO:** Corrobora.
- **Fontes:** [G-AI](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide), [G-REL](https://developers.google.com/search/docs/crawling-indexing/qualify-outbound-links).

<a id="resource-page"></a>

#### Página de recursos com curadoria

- **O que é:** Universidade, associação ou especialista mantém uma lista de links úteis e escolhe o que entra.
- **Regra:** Sugerir uma página é legítimo. Lista que aceita quem paga ou devolve o link é diretório de baixa qualidade ou troca de links.
- **`rel`:** sem atributo.
- **SEO:** Pode contar como sinal. **GEO:** Corrobora.
- **Fontes:** [G-SPAM](https://developers.google.com/search/docs/essentials/spam-policies#link-spam), [G-REL](https://developers.google.com/search/docs/crawling-indexing/qualify-outbound-links).

<a id="unlinked-mention"></a>

#### Menção sem link

- **O que é:** A marca é citada no texto, sem link. Não é backlink, e entra aqui porque importa em GEO.
- **Regra:** Pedir o link em uma menção verdadeira é legítimo. O Google diz que buscar menções inautênticas não ajuda tanto quanto parece.
- **`rel`:** não se aplica.
- **SEO:** Sem link, sem sinal de link. **GEO:** Depende de quem escreveu.
- **Fontes:** [G-AI](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide), [AHREFS-75K](https://ahrefs.com/blog/ai-overview-brand-correlation/), [AHREFS-AI](https://ahrefs.com/blog/ai-brand-visibility-correlations/).

<a id="wikipedia-reference"></a>

#### Referência na Wikipédia

- **O que é:** Um editor usa a página como fonte de uma afirmação em um artigo.
- **Regra:** Links externos dos artigos levam `nofollow`. Incluir o próprio site é conflito de interesse e transforma a referência em autodeclaração.
- **`rel`:** `nofollow`.
- **SEO:** Tráfego e descoberta; o atributo é uma dica. **GEO:** Corrobora.
- **Fontes:** [G-2019](https://developers.google.com/search/blog/2019/09/evolving-nofollow-new-ways-to-identify), [QRG](https://static.googleusercontent.com/media/guidelines.raterhub.com/en//searchqualityevaluatorguidelines.pdf), [OBS](https://en.wikipedia.org/wiki/Backlink).

<a id="community-recommendation"></a>

#### Recomendação de usuário real

- **O que é:** Um cliente ou membro da comunidade recomenda a marca em fórum, grupo ou site de perguntas.
- **Regra:** Responda com a conta identificada da marca. Usuário falso é fabricação, não comunidade.
- **`rel`:** `ugc`, `nofollow`.
- **SEO:** Tráfego e descoberta; o atributo é uma dica. **GEO:** Corrobora.
- **Fontes:** [G-REL](https://developers.google.com/search/docs/crawling-indexing/qualify-outbound-links), [G-AI](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide), [FUDAN](https://arxiv.org/abs/2610.11932).
<!-- END:voice-independent -->

### Voz combinada

<!-- BEGIN:voice-arranged -->
<a id="unpaid-guest-post"></a>

#### Guest post sem pagamento

- **O que é:** Você escreve para outro site, assinado por você, e o veículo aceita o texto sem pagamento.
- **Regra:** O Google aceita guest post que informa o leitor e recomenda fortemente o `rel` adequado nos links. Larga escala, texto repetido ou âncora com palavra-chave o tornam spam de links. Quem decide o atributo é o veículo.
- **`rel`:** `nofollow`.
- **SEO:** Tráfego e descoberta; o atributo é uma dica. **GEO:** Repete o que a marca diz.
- **Fontes:** [G-2021](https://developers.google.com/search/blog/2021/07/link-tagging-and-link-spam-update), [G-2017](https://developers.google.com/search/blog/2017/05/a-reminder-about-links-in-large-scale), [G-SPAM](https://developers.google.com/search/docs/essentials/spam-policies#link-spam).

<a id="paid-guest-post"></a>

#### Guest post pago ou publieditorial

- **O que é:** A empresa paga pela publicação de um artigo, seja quem for que o escreva.
- **Regra:** Link com `sponsored` (`nofollow` também é aceito) e rótulo visível para o leitor. Sem o atributo, é link comprado. Para o site que hospeda, a política de reputação do site também pode se aplicar.
- **`rel`:** `sponsored`.
- **SEO:** Tráfego e descoberta; o atributo é uma dica. **GEO:** Repete o que a marca diz.
- **Fontes:** [G-SPAM](https://developers.google.com/search/docs/essentials/spam-policies#link-spam), [G-REP](https://developers.google.com/search/docs/essentials/spam-policies), [G-2021](https://developers.google.com/search/blog/2021/07/link-tagging-and-link-spam-update), [CDC](https://www.planalto.gov.br/ccivil_03/leis/l8078compilado.htm), [FTC](https://www.law.cornell.edu/cfr/text/16/255.5).

<a id="link-insertion"></a>

#### Inserção paga de link (niche edit)

- **O que é:** Pagamento para incluir um link em um artigo que já existe.
- **Regra:** Mesma regra de qualquer link pago, `sponsored` e identificação. Costuma ser vendida justamente sem o atributo, e aí viola a política.
- **`rel`:** `sponsored`.
- **SEO:** Tráfego e descoberta; o atributo é uma dica. **GEO:** Repete o que a marca diz.
- **Fontes:** [G-SPAM](https://developers.google.com/search/docs/essentials/spam-policies#link-spam), [G-REL](https://developers.google.com/search/docs/crawling-indexing/qualify-outbound-links).

<a id="sponsorship"></a>

#### Link de patrocínio

- **O que é:** Evento, podcast, time ou projeto aponta para quem o patrocina.
- **Regra:** Legítimo com `sponsored`. O ganho é público e um fato verificável, o de que a empresa apoiou o projeto.
- **`rel`:** `sponsored`.
- **SEO:** Tráfego e descoberta; o atributo é uma dica. **GEO:** Repete o que a marca diz.
- **Fontes:** [G-REL](https://developers.google.com/search/docs/crawling-indexing/qualify-outbound-links), [G-SPAM](https://developers.google.com/search/docs/essentials/spam-policies#link-spam).

<a id="affiliate"></a>

#### Link de afiliado

- **O que é:** Quem aponta recebe comissão pela venda.
- **Regra:** O Google pede `sponsored` em link de afiliado, criado à mão ou de forma automática, e pode aplicar ação manual quando falta a marcação.
- **`rel`:** `sponsored`.
- **SEO:** Tráfego e descoberta; o atributo é uma dica. **GEO:** Repete o que a marca diz.
- **Fontes:** [G-2021](https://developers.google.com/search/blog/2021/07/link-tagging-and-link-spam-update), [G-REL](https://developers.google.com/search/docs/crawling-indexing/qualify-outbound-links), [FTC](https://www.law.cornell.edu/cfr/text/16/255.5).

<a id="influencer-gift"></a>

#### Influenciador ou produto grátis para análise

- **O que é:** Dinheiro, produto grátis ou outro benefício em troca de conteúdo com link.
- **Regra:** Produto em troca de link está na lista de spam de links quando o link não é marcado. Use `sponsored` e identifique a relação no conteúdo.
- **`rel`:** `sponsored`.
- **SEO:** Tráfego e descoberta; o atributo é uma dica. **GEO:** Repete o que a marca diz.
- **Fontes:** [G-SPAM](https://developers.google.com/search/docs/essentials/spam-policies#link-spam), [QRG](https://static.googleusercontent.com/media/guidelines.raterhub.com/en//searchqualityevaluatorguidelines.pdf), [FTC](https://www.law.cornell.edu/cfr/text/16/255.5), [CDC](https://www.planalto.gov.br/ccivil_03/leis/l8078compilado.htm).

<a id="partner-link"></a>

#### Link de parceiro, fornecedor ou cliente

- **O que é:** Empresas com relação real se citam, como uma lista de revendas ou um case publicado.
- **Regra:** Legítimo quando o link informa o leitor. Contrato que exige o link, sem deixar o outro lado qualificá-lo, está na lista de spam de links.
- **`rel`:** depende do acordo.
- **SEO:** Pode contar como sinal. **GEO:** Depende de quem escreveu.
- **Fontes:** [G-SPAM](https://developers.google.com/search/docs/essentials/spam-policies#link-spam), [G-REL](https://developers.google.com/search/docs/crawling-indexing/qualify-outbound-links).

<a id="testimonial-link"></a>

#### Link de depoimento

- **O que é:** Sua empresa dá um depoimento sobre um fornecedor, que o publica com link para o seu site.
- **Regra:** Só sobre o que você usou. Desconto ou serviço em troca o torna link pago, com `sponsored`.
- **`rel`:** depende do acordo.
- **SEO:** Pode contar como sinal. **GEO:** Depende de quem escreveu.
- **Fontes:** [G-SPAM](https://developers.google.com/search/docs/essentials/spam-policies#link-spam), [FTC](https://www.law.cornell.edu/cfr/text/16/255.5).
<!-- END:voice-arranged -->

### Voz autodeclarada

<!-- BEGIN:voice-self -->
<a id="social-profile"></a>

#### Perfil social ou profissional

- **O que é:** O link para o site na conta da própria marca no LinkedIn, YouTube, Instagram e outros.
- **Regra:** Mantenha nome, descrição e endereço iguais em todos. As diretrizes de avaliadores dizem que contas mantidas pela empresa não são fonte independente sobre ela.
- **`rel`:** `nofollow`, `ugc`.
- **SEO:** Tráfego e descoberta; o atributo é uma dica. **GEO:** Repete o que a marca diz.
- **Fontes:** [QRG](https://static.googleusercontent.com/media/guidelines.raterhub.com/en//searchqualityevaluatorguidelines.pdf), [G-2019](https://developers.google.com/search/blog/2019/09/evolving-nofollow-new-ways-to-identify).

<a id="business-directory"></a>

#### Diretório ou cadastro de empresa

- **O que é:** Cadastro com nome, endereço, telefone e link, em geral preenchido pela empresa.
- **Regra:** Escolha diretórios que clientes usam. Diretório de baixa qualidade está na lista de spam de links, e cadastro pago pede `sponsored`.
- **`rel`:** depende do acordo.
- **SEO:** Pode contar como sinal. **GEO:** Repete o que a marca diz.
- **Fontes:** [G-SPAM](https://developers.google.com/search/docs/essentials/spam-policies#link-spam), [G-REL](https://developers.google.com/search/docs/crawling-indexing/qualify-outbound-links).

<a id="press-release"></a>

#### Press release distribuído

- **O que é:** Texto da própria empresa, enviado a muitos sites por um serviço de distribuição.
- **Regra:** Âncora otimizada em release distribuído está na lista de spam de links. Cem cópias continuam sendo uma fonte, a empresa. Se a distribuição é paga, use `sponsored`.
- **`rel`:** `nofollow`.
- **SEO:** Tráfego e descoberta; o atributo é uma dica. **GEO:** Repete o que a marca diz.
- **Fontes:** [G-SPAM](https://developers.google.com/search/docs/essentials/spam-policies#link-spam), [G-REP](https://developers.google.com/search/docs/essentials/spam-policies).

<a id="republished-content"></a>

#### Conteúdo republicado (Medium, LinkedIn)

- **O que é:** Seu artigo publicado de novo em uma plataforma aberta, com link para o original.
- **Regra:** Publique antes no seu site e use `rel=canonical` para o original onde a plataforma permitir. Amplia o alcance, não é uma segunda opinião.
- **`rel`:** depende do acordo.
- **SEO:** Tráfego e descoberta; o atributo é uma dica. **GEO:** Repete o que a marca diz.
- **Fontes:** [G-2017](https://developers.google.com/search/blog/2017/05/a-reminder-about-links-in-large-scale), [FUDAN](https://arxiv.org/abs/2610.11932).

<a id="repository-documentation"></a>

#### Repositório, base de dados ou documentação

- **O que é:** Link em um projeto que você mesmo publica, como este no GitHub.
- **Regra:** O GitHub aplica `nofollow` aos links do README. O valor independente vem depois, quando outra pessoa usa e cita o projeto.
- **`rel`:** `nofollow`.
- **SEO:** Tráfego e descoberta; o atributo é uma dica. **GEO:** Repete o que a marca diz.
- **Fontes:** [G-2019](https://developers.google.com/search/blog/2019/09/evolving-nofollow-new-ways-to-identify), [OBS](https://en.wikipedia.org/wiki/Backlink).

<a id="own-sites"></a>

#### Link entre sites próprios

- **O que é:** Sites da empresa, do fundador, do produto e do grupo que apontam uns para os outros.
- **Regra:** Legítimo quando a propriedade é visível e o link ajuda o leitor. Muitos sites criados só para apontar formam uma rede privada.
- **`rel`:** sem atributo.
- **SEO:** Pode contar como sinal. **GEO:** Repete o que a marca diz.
- **Fontes:** [G-SPAM](https://developers.google.com/search/docs/essentials/spam-policies#link-spam), [QRG](https://static.googleusercontent.com/media/guidelines.raterhub.com/en//searchqualityevaluatorguidelines.pdf).

<a id="footer-credit-widget"></a>

#### Crédito no rodapé, tema ou widget

- **O que é:** "Site criado por" no rodapé de cliente, ou link embutido em tema, selo ou widget.
- **Regra:** Links distribuídos em larga escala em rodapés e links com palavra-chave em widgets estão na lista de spam de links. Use o nome da marca, `nofollow` e o aval do cliente.
- **`rel`:** `nofollow`.
- **SEO:** Tráfego e descoberta; o atributo é uma dica. **GEO:** Repete o que a marca diz.
- **Fontes:** [G-SPAM](https://developers.google.com/search/docs/essentials/spam-policies#link-spam).

<a id="own-comment-forum"></a>

#### Comentário ou post em fórum feito pela marca

- **O que é:** A empresa responde a uma pergunta e aponta para a própria página.
- **Regra:** Identifique-se e responda no próprio post. Âncora otimizada em comentário e assinatura está na lista de spam de links.
- **`rel`:** `ugc`, `nofollow`.
- **SEO:** Tráfego e descoberta; o atributo é uma dica. **GEO:** Repete o que a marca diz.
- **Fontes:** [G-SPAM](https://developers.google.com/search/docs/essentials/spam-policies#link-spam), [G-REL](https://developers.google.com/search/docs/crawling-indexing/qualify-outbound-links), [FUDAN](https://arxiv.org/abs/2610.11932).
<!-- END:voice-self -->

### Voz fabricada

<!-- BEGIN:voice-manipulated -->
<a id="excessive-exchange"></a>

#### Troca excessiva de links

- **O que é:** "Aponte para mim que eu aponto para você" em escala, inclusive em triângulo e em páginas de parceiros feitas só para isso.
- **Regra:** A política fala em excesso. Duas empresas que se citam por motivo real não são o alvo.
- **`rel`:** não se aplica.
- **SEO:** Viola a política de spam. **GEO:** Risco, sem valor de prova.
- **Fontes:** [G-SPAM](https://developers.google.com/search/docs/essentials/spam-policies#link-spam).

<a id="unmarked-paid-link"></a>

#### Link comprado sem atributo

- **O que é:** "Dofollow" vendido por unidade ou em pacote, com métrica de domínio como argumento.
- **Regra:** Pergunte ao vendedor se ele aceita `sponsored`. A recusa mostra que o produto à venda é o sinal de ranqueamento.
- **`rel`:** não se aplica.
- **SEO:** Viola a política de spam. **GEO:** Risco, sem valor de prova.
- **Fontes:** [G-SPAM](https://developers.google.com/search/docs/essentials/spam-policies#link-spam), [G-MANUAL](https://support.google.com/webmasters/answer/9044175), [BING](https://www.bing.com/webmasters/help/webmaster-guidelines-30fba23a).

<a id="pbn"></a>

#### Rede privada de blogs (PBN)

- **O que é:** Sites mantidos só para apontar para outros, muitas vezes em domínio expirado e com dono oculto.
- **Regra:** O Bing cita redes privadas como violação. No Google, entra em spam de links e, com domínio reaproveitado, em abuso de domínio expirado.
- **`rel`:** não se aplica.
- **SEO:** Viola a política de spam. **GEO:** Risco, sem valor de prova.
- **Fontes:** [G-SPAM](https://developers.google.com/search/docs/essentials/spam-policies#link-spam), [BING](https://www.bing.com/webmasters/help/webmaster-guidelines-30fba23a).

<a id="automated-links"></a>

#### Links e menções automatizados

- **O que é:** Programas ou serviços que criam links, comentários, perfis ou menções em massa.
- **Regra:** A definição de spam do Google também cobre a tentativa de manipular respostas de IA generativa na Busca, então o "pacote de GEO" com menções não escapa da regra.
- **`rel`:** não se aplica.
- **SEO:** Viola a política de spam. **GEO:** Risco, sem valor de prova.
- **Fontes:** [G-SPAM](https://developers.google.com/search/docs/essentials/spam-policies#link-spam), [G-AI](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide).

<a id="hacked-link"></a>

#### Link injetado ou oculto

- **O que é:** Link colocado em um site sem permissão do dono, ou que o leitor não consegue ver.
- **Regra:** É conteúdo invadido, além de spam de links. Se está no seu site, trate como incidente de segurança.
- **`rel`:** não se aplica.
- **SEO:** Viola a política de spam. **GEO:** Risco, sem valor de prova.
- **Fontes:** [G-SPAM](https://developers.google.com/search/docs/essentials/spam-policies#link-spam).
<!-- END:voice-manipulated -->

## O que é autodeclaração

Autodeclaração é toda afirmação sobre a marca cujo texto a marca escreveu, pagou ou aprovou, seja qual for o site que a publica. "A empresa X é especialista em Y" no próprio site, no LinkedIn, em um guest post e em cem cópias de um press release continua sendo uma fonte, a empresa X.

As [diretrizes para avaliadores de qualidade do Google](https://static.googleusercontent.com/media/guidelines.raterhub.com/en//searchqualityevaluatorguidelines.pdf) seguem essa separação. A orientação ao avaliador é desconfiar do que o site diz sobre si quando há conflito de interesse, procurar fontes que a empresa não criou e, se as versões divergem, ficar com as fontes independentes confiáveis (seções 2.5 e 3.3). A análise de influenciador pago também é tratada como menos confiável (seção 3.4). Os avaliadores não definem a posição de uma página. O documento mostra o que o Google quer que seus sistemas reconheçam.

### Para que a autodeclaração serve

- **Deixar o fato legível:** nome, categoria, cidade, serviço, fundador e data iguais em todos os lugares.
- **Abrir a associação:** uma marca pouco conhecida passa a ter texto que a liga a uma categoria.
- **Levar o fato a um site que as IAs já consultam:** o lugar pesa mais do que a quantidade, no experimento da Universidade Fudan.
- **Alcançar o leitor do veículo:** é o motivo mais sólido para um guest post ou publieditorial.

### Para que a autodeclaração não serve

- **Provar qualidade:** "a melhor", "líder" e "referência" pedem uma fonte que não seja a marca.
- **Simular consenso:** o mesmo texto em muitos sites tem uma origem só.
- **Substituir a prova na própria página:** case, dado, método e autor identificado.

### Como um guest post pode valer mais do que autodeclaração

- Leve um fato que o leitor possa conferir, como dado, método publicado ou registro oficial, com link para a fonte.
- Escreva sobre o assunto, e mencione a marca uma vez, no ponto em que ela informa algo.
- Aceite a edição do veículo. Quanto mais o editor decide, menos o texto é só a voz da marca.
- Identifique o autor, o vínculo dele com a empresa e o pagamento, se houver.

## O que ajuda em SEO e o que ajuda em GEO

| Pergunta | SEO | GEO |
|---|---|---|
| O link precisa existir? | Sim, para contar como link | Não. A menção em texto também é lida |
| O `rel` importa? | Sim. Define se o link pago cumpre a política | Pouca evidência direta. Em um estudo, follow e nofollow tiveram correlação quase igual |
| O que mais pesa? | Link editorial de página relevante, entre muitos outros sinais | Fontes independentes que concordam, em sites que a IA recupera |
| Quantidade ajuda? | Em escala artificial, vira spam | Lugar e independência contam mais do que volume |
| Guest post serve? | Para público e descoberta, com `rel` adequado | Para repetir um fato com clareza. Não é prova independente |
| O que é arriscado? | Comprar sinal de ranqueamento | Comprar menções para manipular a resposta |

**A regra é uma só no Google.** A [política de spam](https://developers.google.com/search/docs/essentials/spam-policies) inclui a tentativa de manipular respostas de IA generativa na Busca, e o [guia de IA generativa](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide) diz que buscar menções inautênticas não ajuda tanto quanto parece. O [Bing](https://www.bing.com/webmasters/help/webmaster-guidelines-30fba23a) lista compra de links, redes privadas e promoção social artificial entre as práticas que reduzem o ranqueamento e a visibilidade nas respostas do Copilot.

**Link ainda conta.** O Google mantém sistemas de análise de links e o PageRank entre os [sistemas centrais de ranqueamento](https://developers.google.com/search/docs/appearance/ranking-systems-guide), e as respostas de IA na Busca usam páginas recuperadas por esses sistemas.

### Por objetivo

| Objetivo | Tipos que servem |
|---|---|
| Apresentar uma marca nova com consistência | Perfil, diretório relevante, repositório, guest post com fato verificável |
| Ganhar autoridade de link | Link editorial, imprensa, citação de dado próprio, página de recursos |
| Ser recomendada em resposta de IA | Análise independente, imprensa, recomendação de usuário real, menção sem link |
| Alcançar um público específico | Publieditorial, patrocínio, afiliado, influenciador, sempre identificados |

## O que os estudos mostram

<!-- BEGIN:evidence -->
| Estudo | O que encontrou | Limite |
|---|---|---|
| [Ahrefs, 2025](https://ahrefs.com/blog/ai-overview-brand-correlation/) | Em 75 mil marcas, as menções à marca na web tiveram correlação de 0,664 com a presença nas AI Overviews, contra 0,218 da quantidade de backlinks. | Correlação, não causa. Domínios com DR acima de 40. Quem publica vende software de SEO. |
| [Ahrefs, 2025](https://ahrefs.com/blog/ai-brand-visibility-correlations/) | No ChatGPT, AI Mode e AI Overviews, as menções à marca na web tiveram correlação de 0,66 a 0,71, e as menções no YouTube, cerca de 0,737. | Correlação, não causa. Não separa menção paga, própria e independente. |
| [Semrush, 2025](https://www.semrush.com/blog/backlinks-ai-search-study/) | Em mil domínios, links follow e nofollow tiveram quase a mesma correlação com menções em IA (Spearman de 0,504 e 0,509). | Correlação. Site grande acumula os dois tipos, então não mostra que um link nofollow causa a menção. Quem publica vende software de SEO. |
| [Ahrefs, 2026](https://ahrefs.com/blog/self-promotional-content-ai-seo-experiment/) | Com 34 páginas autopromocionais e 9.886 respostas, 82% das novas menções a uma conferência pouco conhecida vieram em respostas que citavam essas páginas. No produto já conhecido, 6%. Em 43% das respostas que citaram uma página sobre a conferência, ela não foi mencionada. | Uma empresa testando as próprias marcas, em domínios fortes, de fevereiro a maio de 2026. |
| [arXiv 2610.11932, 2026](https://arxiv.org/abs/2610.11932) | 8 de 10 plataformas de busca com IA citaram um conceito inventado em até sete dias após posts comuns. Um artigo em site que a plataforma já citava teve mais impacto do que mais de 20 posts equivalentes em sites pouco citados. | Preprint. Temas inventados, sem fonte concorrente. Mostra uma fragilidade da busca com IA, não um método a copiar. |
| [arXiv 2509.08919, 2025](https://arxiv.org/abs/2509.08919) | A busca com IA mostrou forte preferência por mídia conquistada (fontes de terceiros com autoridade) em relação a conteúdo da marca e social, comparada à mistura mais equilibrada do Google. | Preprint de 2025, lido aqui pelo resumo. "Conquistada" não confere se um artigo específico foi pago. |
<!-- END:evidence -->

Nenhum desses estudos isola o efeito de um guest post pago sobre a recomendação por IA. Quem promete esse número precisa mostrar a medição.

## Checklist antes de aceitar ou publicar um link

1. Quem escreveu o texto? Se foi a marca, conte como autodeclaração.
2. Houve dinheiro, produto, desconto, comissão ou troca? Use `sponsored` e identifique para o leitor.
3. O veículo aceita `sponsored`? Se a resposta é não, o que está à venda é o sinal de ranqueamento.
4. O link continuaria útil se buscadores não existissem? Se não, o motivo é só manipular.
5. A âncora é o nome da marca ou uma descrição natural? Palavra-chave exata repetida é sinal de esquema.
6. O mesmo texto está em outros sites? Cópias não somam fontes.
7. A afirmação sobre a marca tem prova que o leitor possa abrir?
8. Alguma fonte que a marca não controla diz o mesmo? É ela que corrobora.

**Publicidade identificada é obrigação legal no Brasil.** O [Código de Defesa do Consumidor](https://www.planalto.gov.br/ccivil_03/leis/l8078compilado.htm) exige que o consumidor identifique a publicidade como tal, de forma fácil e imediata (art. 36). O atributo `rel` fala com o buscador e não substitui o rótulo visível. Nos Estados Unidos, a [16 CFR 255.5](https://www.law.cornell.edu/cfr/text/16/255.5) trata da divulgação de vínculos entre quem recomenda e quem vende. Este guia não é orientação jurídica.

## FAQ

**Guest post é backlink dofollow ou nofollow?**
Guest post é um formato de conteúdo, e o atributo depende do veículo. O Google recomenda fortemente o `rel` adequado nos links de guest posts e posts patrocinados. Se houve pagamento, o valor indicado é `sponsored`. Se não houve, `nofollow` é a escolha conservadora, e a decisão é de quem publica.

**Comprar backlink é proibido?**
Comprar link para publicidade não é proibido pelo Google, desde que o link leve `sponsored` ou `nofollow`. A violação é comprar ou vender link para melhorar a posição. A consequência pode ser o link ser desconsiderado ou o site receber ação manual, que aparece no Search Console.

**Link nofollow serve para alguma coisa?**
Link nofollow traz visitantes, ajuda a página a ser descoberta e é tratado como dica pelo Google desde 2019. Em GEO, o texto em volta do link também é lido. Um nofollow em um veículo que o seu público lê costuma valer mais do que um link sem atributo em site sem leitores.

**Guest post pago ajuda a ser recomendado por IA?**
Guest post pago pode colocar a marca em uma página que a IA consulta, e o conteúdo continua sendo o que a marca diz de si. Os estudos reunidos aqui não medem guest post pago isoladamente. Em um experimento de autopromoção, 43% das respostas que citaram uma página sobre uma conferência não mencionaram a conferência.

**Devo rejeitar (disavow) links ruins?**
A maioria dos sites não precisa da ferramenta. O [Google](https://support.google.com/webmasters/answer/2648487) indica o disavow só quando há um número considerável de links artificiais e eles causaram, ou devem causar, uma ação manual. Usada de forma errada, a ferramenta pode prejudicar o desempenho do site.

**Quantos backlinks são necessários?**
Não existe número publicado pelo Google. Contar links também esconde a diferença que importa, porque dez fontes independentes e dez cópias do mesmo press release somam dez links e não têm o mesmo valor como prova.

## Método e limitações

- As regras foram lidas na documentação oficial em 2026-12-18, e cada tipo cita a fonte. A data da fonte é a da última atualização publicada, ou `n/d` quando a página não informa.
- A divisão por voz e a coluna de GEO são uma **classificação do autor**, apoiada nas diretrizes de avaliadores e nos estudos citados. Nenhum buscador ou empresa de IA publica essa tabela.
- Os estudos de correlação não provam causa, e parte deles vem de empresas que vendem software de SEO.
- O `nofollow` da Wikipédia e do GitHub foi conferido no HTML de uma página de cada site em 2026-12-18. As plataformas podem mudar.
- O autor dirige uma agência de SEO e tem interesse comercial no tema. Não há patrocínio nem link de afiliado.
- Ficou de fora o Código do CONAR, porque o site oficial não abriu na conferência, e preços de guest post, porque não há fonte pública confiável.

## Fontes

<!-- BEGIN:sources -->
| Id | Fonte | Quem publica | Data |
|---|---|---|---|
| G-SPAM | [Spam policies for Google web search (link spam)](https://developers.google.com/search/docs/essentials/spam-policies#link-spam) | Google | 2026-11-23 |
| G-REP | [Spam policies for Google web search (site reputation policy)](https://developers.google.com/search/docs/essentials/spam-policies) | Google | 2026-11-23 |
| G-REL | [Qualify your outbound links to Google](https://developers.google.com/search/docs/crawling-indexing/qualify-outbound-links) | Google | 2025-12-10 |
| G-LINKS | [SEO Link Best Practices for Google](https://developers.google.com/search/docs/crawling-indexing/links-crawlable) | Google | 2025-12-10 |
| G-2019 | [Evolving "nofollow", new ways to identify the nature of links](https://developers.google.com/search/blog/2019/09/evolving-nofollow-new-ways-to-identify) | Google | 2019-09 |
| G-2021 | [A reminder on qualifying links and our link spam update](https://developers.google.com/search/blog/2021/07/link-tagging-and-link-spam-update) | Google | 2021-07 |
| G-2017 | [A reminder about links in large-scale article campaigns](https://developers.google.com/search/blog/2017/05/a-reminder-about-links-in-large-scale) | Google | 2017-05-25 |
| G-RANK | [A Guide to Google Search Ranking Systems](https://developers.google.com/search/docs/appearance/ranking-systems-guide) | Google | 2026-12-01 |
| G-AI | [Google's Guide to Optimizing for Generative AI Features on Google Search](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide) | Google | 2026-12-02 |
| G-MANUAL | [Manual actions report](https://support.google.com/webmasters/answer/9044175) | Google | n/d |
| G-DISAVOW | [Disavow links to your site](https://support.google.com/webmasters/answer/2648487) | Google | n/d |
| QRG | [Search Quality Rater Guidelines, sections 2.5, 3.3 and 3.4](https://static.googleusercontent.com/media/guidelines.raterhub.com/en//searchqualityevaluatorguidelines.pdf) | Google | 2026-12-10 |
| BING | [Bing Webmaster Guidelines](https://www.bing.com/webmasters/help/webmaster-guidelines-30fba23a) | Microsoft | n/d |
| CDC | [Lei 8.078/1990 (Código de Defesa do Consumidor), arts. 36 a 38](https://www.planalto.gov.br/ccivil_03/leis/l8078compilado.htm) | Planalto | 1990 |
| FTC | [16 CFR 255.5, Disclosure of material connections](https://www.law.cornell.edu/cfr/text/16/255.5) | FTC, via Cornell LII | n/d |
| AHREFS-75K | [An Analysis of AI Overview Brand Visibility Factors (75K Brands Studied)](https://ahrefs.com/blog/ai-overview-brand-correlation/) | Ahrefs | 2025-05-26 |
| AHREFS-AI | [Top Brand Visibility Factors in ChatGPT, AI Mode, and AI Overviews (75k Brands Studied)](https://ahrefs.com/blog/ai-brand-visibility-correlations/) | Ahrefs | 2025-12-12 |
| AHREFS-SELF | [Self-Promotional Content Works, Until It Backfires (AI SEO Experiment)](https://ahrefs.com/blog/self-promotional-content-ai-seo-experiment/) | Ahrefs | 2026 |
| SEMRUSH | [Do Backlinks Still Matter in AI Search? Insights from 1,000 Domains](https://www.semrush.com/blog/backlinks-ai-search-study/) | Semrush | 2025-10-16 |
| FUDAN | [From Public Posts to AI-Search Citations: Measuring the Fragility of AI Search](https://arxiv.org/abs/2610.11932) | arXiv 2610.11932 | 2026-10-08 |
| EARNED | [Generative Engine Optimization: How to Dominate AI Search](https://arxiv.org/abs/2509.08919) | arXiv 2509.08919 | 2025-09-10 |
| OBS | [HTML of a Wikipedia article and of a GitHub README, read by the author](https://en.wikipedia.org/wiki/Backlink) | Lucas Ferraz | 2026-12-18 |
<!-- END:sources -->

Os dados estão em [`data/backlinks.json`](data/backlinks.json) e [`data/backlinks.csv`](data/backlinks.csv). Para alterar, edite o JSON e rode `python scripts/build.py`.

## Saiba mais

- [O que é backlink](https://lucasferrazseo.com/glossario/backlink/) (glossário da Lucas Ferraz SEO)
- [Como conseguir backlinks](https://lucasferrazseo.com/blog/seo-estrategico/como-conseguir-backlinks/) (blog da Lucas Ferraz SEO)
- [Comprar backlinks vale a pena?](https://lucasferrazseo.com/blog/seo-estrategico/comprar-backlinks/) (blog da Lucas Ferraz SEO)
- [Fatores de ranqueamento do Google](https://lucasferraz.com/blog/fatores-de-ranqueamento-do-google/) (lucasferraz.com)

## Repositórios relacionados

- [diretorios-seo-local](https://github.com/LucasFerrazSEO/diretorios-seo-local): diretórios brasileiros para SEO local.
- [politicas-de-avaliacoes-online](https://github.com/LucasFerrazSEO/politicas-de-avaliacoes-online): regras de avaliação paga e incentivada por plataforma.
- [geo-measurement-protocol](https://github.com/LucasFerrazSEO/geo-measurement-protocol): protocolo para medir citação por IA.
- [awesome-generative-engine-optimization](https://github.com/LucasFerrazSEO/awesome-generative-engine-optimization): fontes primárias sobre GEO.

## Autor e licença

[Lucas Ferraz](https://lucasferraz.com) ([ORCID](https://orcid.org/0009-0004-1265-7226)), fundador da [Lucas Ferraz SEO](https://lucasferrazseo.com). Conteúdo sob [CC BY 4.0](LICENSE) e código sob [MIT](LICENSE-CODE). Correções são bem-vindas, veja [CONTRIBUTING.md](CONTRIBUTING.md).
