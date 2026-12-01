// Gera dist/robots.txt. Só tem efeito quando o site está na raiz de um domínio
// próprio; num endereço do tipo utilizador.github.io/projeto é ignorado.
import { site, absoluta } from '../lib/site.js';

export function GET() {
  const texto = site.emTeste
    ? 'User-agent: *\nDisallow: /\n'
    : `User-agent: *\nAllow: /\n\nSitemap: ${absoluta('sitemap.xml')}\n`;
  return new Response(texto, { headers: { 'Content-Type': 'text/plain; charset=utf-8' } });
}
