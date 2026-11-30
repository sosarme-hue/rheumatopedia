# Blog de Rheumatopedia: tres entradas a la semana

Tarea programada (lunes, miércoles y viernes). Cada pasada publica una entrada nueva en español y en inglés.

1. Clona la rama `fuente` de sosarme-hue/rheumatopedia en /home/user/rheuma-fuente y la rama `main` en /home/user/rheuma-web. `pip install markdown pillow` si falta.
2. Lee los títulos de src/es/blog/*.md para no repetir tema. Tipos que se alternan: novedad contrastada (EULAR, ACR, SER, EMA, AEMPS, FDA, ensayos en NEJM, Lancet, Ann Rheum Dis, Arthritis Rheumatol), duda frecuente, consejo práctico para el día a día, día mundial o efeméride próxima, historia o personaje de la reumatología.
3. Escribe src/es/blog/AAAA-MM-DD-slug.md (fecha de hoy) con cabecera `title`, `desc`, `img` (clave que exista en assets/img/*.jpg y en src/imagenes.json, distinta de las 3 entradas anteriores), `img_alt`, `img_pie`. 500-800 palabras, castellano de España, tono de médico divulgador. 3-6 enlaces relativos a fichas existentes (../../enfermedades/slug/, ../../farmacos/slug/...). Termina con `## Fuentes`: 2-4 fuentes reales, sin inventar DOI ni URL.
4. Escribe la versión inglesa en src/en/blog/AAAA-MM-DD-slug-en-ingles.md con la misma cabecera más `es: <slug español>`. Los enlaces se escriben con las rutas españolas: el generador los traduce.
5. Noticias: compruébalas con WebSearch en al menos dos fuentes fiables. Nada de consejos personalizados; no cambiar medicación sin consultar; urgencias, 112.
6. `python3 build.py && python3 tools/checklinks.py dist`: 0 enlaces rotos (ignora los `${...}` de JavaScript).
7. Publica: en /home/user/rheuma-web, `cp -r /home/user/rheuma-fuente/dist/. . && git clean -fdq assets/img`, commit «Blog: <título>» y push a main. Despliega con Hostinger hosting_git_deploy-website-repository (u235595016, rheumatopedia.com, https://github.com/sosarme-hue/rheumatopedia.git, rama main, directory ""). Comprueba con hosting_files_list-website-and-directories (path "blog") que está la carpeta nueva. Nunca borres public_html ni img/ ni uses deploy-static-site-archive.
8. Commit y push de los .md nuevos a la rama `fuente`.
