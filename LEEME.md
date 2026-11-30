# Rheumatopedia: código fuente

La web publicada está en la rama `main` (solo la carpeta `dist` generada). Esta rama `fuente` tiene el generador.

    python3 build.py      # genera dist/ (430 páginas, ES y EN)

Para publicar: copia `dist/` sobre `main`, haz commit y push, y despliega en Hostinger (hosting_git_deploy-website-repository, u235595016, rheumatopedia.com, rama main, carpeta raíz).
Los congresos se leen de `src/eventos.json` (copia de /mnt/project-files/eventos-pedias/datos/reumatologia.json).
Las fotos están en `assets/img/`; las que falten las descarga el servidor con /_img/traer.php.
