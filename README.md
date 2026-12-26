# Kairo Repository

1. Crie um repositório público `kairo-repository` no GitHub.
2. Envie os arquivos desta pasta para a raiz da branch `main`.
3. No index.html do Kairo, configure `repositoryURL: 'https://github.com/SEU-USUARIO/kairo-repository'`. A loja busca `catalog.json` via raw.githubusercontent.com.
4. Opcional: Settings > Pages > Deploy from a branch > main / (root). O site ficará em https://SEU-USUARIO.github.io/kairo-repository/.

Para adicionar um app, crie uma pasta em apps/, coloque o .kapp e um PNG, e o workflow GitHub Actions gerará catalog.json automaticamente quando você enviar alterações para main. Caso Actions esteja desabilitado ou a branch seja protegida, execute `python gerar_catalogo.py` e envie o JSON atualizado. ID e versão precisam corresponder ao pacote. A loja lê o catálogo, não enumera pastas.

Formato: `format: kairo-app/1`, `id`, `name`, `version` (x.y.z), `description`, `icon` (URL HTTPS ou data:image PNG/JPEG/WebP/GIF), `html` (HTML completo com CSS e JS internos). O contador já contém um ícone incorporado; URLs precisam permitir download CORS. Não use SVG remoto, segredos, scripts externos ou dependências CDN dentro do KAPP.
