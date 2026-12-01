import { defineConfig } from 'astro/config';

// Site estático. As páginas saem como ficheiros .html na raiz e todas as
// ligações são relativas, para o mesmo build funcionar em qualquer endereço
// (pré-visualização, GitHub Pages, domínio próprio).
export default defineConfig({
  output: 'static',
  build: { format: 'file' },
  devToolbar: { enabled: false },
  // Os artigos são escritos em Markdown; as aspas ficam como a Tânia as escrever.
  markdown: { smartypants: false },
});
