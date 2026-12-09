# M.A. Telhado Mágico — site institucional

Site estático multipágina para apresentação dos serviços e pedidos de orçamento pelo WhatsApp. A pasta `dist/` contém exclusivamente os arquivos destinados à hospedagem. Nenhuma ferramenta de analytics, anúncio ou armazenamento de formulários está ativa.

## Páginas

- Início, Antes e Depois, Sobre, Contato e Política de privacidade.
- Páginas próprias para limpeza de telhado a seco, limpeza de telhado com jato, limpeza de calçadas, limpeza de fachadas, limpeza de muros e paredes e pintura mecanizada.
- `404.html` personalizada.

O comparador da primeira tela usa imagens **ilustrativas** da mesma residência e traz o aviso “Demonstração ilustrativa”. A seção “Transformações reais” usa as fotografias fornecidas pela empresa. Essas duas fontes não devem ser confundidas ao atualizar o conteúdo.

A seção de reconhecimento usa a fotografia original da premiação sem recortes do rosto, certificado ou troféu. O selo de louros é vetorial e decorativo.

Os ícones das redes sociais vêm do projeto [Simple Icons](https://github.com/simple-icons/simple-icons), sob licença CC0. As marcas pertencem aos respectivos titulares.

## Desenvolvimento e manutenção

Requisito de build: Python 3.10 ou superior, sem pacotes adicionais. O site entregue roda como HTML, CSS e JavaScript estáticos.

```powershell
python build.py
python -m http.server 8000 --directory dist
```

Abra `http://127.0.0.1:8000/`. Edite o conteúdo em `build.py`, o visual em `styles.css` e as interações em `script.js`. Depois execute `python build.py` novamente. Imagens otimizadas ficam em `assets/media/`; fontes locais em `assets/fonts/`. Os arquivos originais enviados pelo cliente continuam na raiz para referência e não entram em `dist/`.

Para trocar uma imagem, preserve a distinção entre material ilustrativo e registros reais, use um nome descritivo, ajuste o texto alternativo e gere uma versão WebP otimizada. Para o comparador, mantenha as duas imagens com o mesmo enquadramento e dimensões. Não acrescente alegações técnicas, preços, avaliações ou cidades sem confirmação.

## Domínio, SEO e publicação

O endereço canônico atual é `https://matelhadomagico.vercel.app`, configurado como padrão em `build.py`. O build gera URLs canônicas absolutas, `og:url`, `og:image`, `sitemap.xml`, a linha do sitemap em `robots.txt` e dados estruturados com URLs públicas. Quando houver domínio próprio, gere o site com `SITE_URL` (sem barra final) e republique o conteúdo de `dist/`:

```powershell
$env:SITE_URL = "https://www.exemplo.com.br"
python build.py
Remove-Item Env:SITE_URL
```

Substitua o exemplo pelo domínio verdadeiro e atualize o padrão em `build.py` para que builds futuros não voltem ao endereço da Vercel. Configure também um redirecionamento permanente do endereço antigo para o novo.

Para Cloudflare Pages, configure o comando de build `python build.py` e o diretório de saída `dist`, conforme a [configuração de build da Cloudflare](https://developers.cloudflare.com/pages/get-started/git-integration/). O [ambiente de build do Pages](https://developers.cloudflare.com/pages/configuration/build-image/) oferece Python; confirme uma versão 3.10 ou superior. Defina `SITE_URL` como variável de ambiente com o domínio público. O arquivo [`_headers`](https://developers.cloudflare.com/pages/configuration/headers/) adiciona cabeçalhos de segurança às respostas estáticas do Pages. A arquitetura não exige servidor, banco de dados nem framework JavaScript. Faça uma prévia na hospedagem, confira links, metadados, formulário e `sitemap.xml`, e só então altere o domínio ou DNS mediante autorização.

Na Vercel, `vercel.json` seleciona a pasta `dist/` já versionada como saída estática e aplica os mesmos cabeçalhos de segurança de `_headers`. O projeto conectado ao GitHub está acessível em [matelhadomagico.vercel.app](https://matelhadomagico.vercel.app/). Esse é o endereço escolhido para indexação agora. Nenhuma configuração de DNS foi alterada.

Verifique a consistência de nome, endereço e telefone com o Perfil da Empresa no Google antes da publicação. Após publicar, envie o sitemap aos mecanismos de busca via Search Console e Bing Webmaster Tools. `llms.txt` não foi incluído: não é necessário para indexação e não substituiria páginas rastreáveis e informações verificáveis.

## Conversões e privacidade

Os links de orçamento usam `https://wa.me/5551996607127`, com mensagens específicas por serviço. O formulário valida nome, telefone, cidade e serviço no navegador e abre uma mensagem pronta no WhatsApp; o visitante pode revisá-la antes de enviar. O site não guarda os dados. O código emite o evento `ma:conversion` para futura integração com GA4, Google Ads ou Meta Pixel; nenhum identificador ou rastreamento está configurado. A política de privacidade deverá ser revista antes de ativar cookies ou medição não essencial.

## Revisão realizada em 9 de dezembro de 2026

- Inspeção visual com Playwright MCP em 320, 375, 390, 430, 768, 1024, 1440 e 1920 px; duas rodadas de refinamento. Sem rolagem horizontal nessas larguras.
- Comparador validado por teclado, mouse e toque; galeria ampliada, menu mobile, FAQ, cabeçalho fixo, indicador de progresso e `prefers-reduced-motion` verificados.
- Formulário validado nos estados inválido e válido, incluindo a URL e o texto formatado para o WhatsApp.
- As 11 páginas publicáveis retornaram HTTP 200; títulos exclusivos, um H1 por página, descrições, imagens com `alt` e links internos verificados. Nenhum erro ou aviso no console durante a navegação testada.
- Os quatro links sociais responderam HTTP 200; o link do Facebook redirecionou para o perfil informado.
- Lighthouse da versão anterior no servidor local (Edge headless): mobile **100 performance / 100 acessibilidade / 100 boas práticas / 100 SEO**; desktop **100 / 100 / 100 / 100**. Mobile: FCP 1087 ms, LCP 1462 ms, TBT 71 ms, CLS 0. Desktop: FCP 484 ms, LCP 484 ms, TBT 78 ms, CLS 0. São medições de laboratório locais, não resultados de campo. Após definir o endereço da Vercel para indexação, canonical e sitemap devem ser validados no site publicado.

## Pendências para futuro domínio próprio e informações comerciais

1. Ao adquirir um domínio próprio, atualizar `SITE_URL`, canonical, Open Graph, sitemap, redirecionamento e propriedade no Search Console.
2. CNPJ `62.427.277/0001-52` e relação com o nome comercial, preferencialmente em comprovante oficial atualizado. O número não foi publicado no site. Uma [consulta de terceiros](https://casadosdados.com.br/solucao/cnpj/62427277-marlo-rodrigo-alves-62427277000152) apresenta telefone e endereço compatíveis, mas não substitui a conferência oficial.
3. Fotografias próprias de limpeza de calçadas, fachadas, muros e pintura mecanizada, se a empresa desejar ilustrar cada página com serviços reais. Atualmente essas páginas não apresentam fotos falsas.
4. A empresa confirmou atendimento em São Leopoldo e região. Antes de citar municípios específicos, confirme cada um com a equipe.

O site está publicado na Vercel, endereço escolhido para indexação no momento; um domínio próprio ainda não foi configurado.
