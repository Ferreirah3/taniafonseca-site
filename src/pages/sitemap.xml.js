// Gera dist/sitemap.xml com o endereço completo de cada página.
import { paginas, enderecoDaPagina } from '../lib/site.js';

export function GET() {
  const entradas = paginas.map((slug) => `  <url><loc>${enderecoDaPagina(slug)}</loc></url>`).join('\n');
  const xml = `<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
${entradas}
</urlset>
`;
  return new Response(xml, { headers: { 'Content-Type': 'application/xml; charset=utf-8' } });
}
