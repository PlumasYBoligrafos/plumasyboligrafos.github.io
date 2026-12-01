# Plumas y Bolígrafos · sitio web

Sitio de la tienda Plumas y Bolígrafos (Mall del Sol, Guayaquil). Se publica gratis con GitHub Pages.

## Cómo cambiar productos, precios y fotos (sin código)

1. Abra **https://plumasyboligrafos.com/admin/** (mientras no haya dominio: `https://jcspinilla.github.io/plumasyboligrafos/admin/`).
2. La primera vez, elija **Sign In Using Access Token** y pegue su clave de GitHub (ver abajo). El navegador la recuerda.
3. Entre a **Catálogo → Productos**. Cada producto se abre con un clic:
   - **Precio con IVA**: déjelo vacío para que diga "Precio a consultar".
   - **Disponibilidad**: Disponible, Últimas unidades o Agotado.
   - **Mostrar en la web**: apáguelo para ocultar un producto sin borrarlo.
   - **Fotos**: suba fotos cuadradas de 1600 px; la primera es la principal.
4. Pulse **Save** (Guardar). La web se actualiza sola en 1 o 2 minutos.

Para agregar un producto nuevo use **Add producto** al final de la lista y póngale un **Número interno** que no se repita.

## Cómo crear la clave de acceso (una sola vez)

1. En GitHub: foto de perfil → **Settings** → **Developer settings** → **Personal access tokens** → **Fine-grained tokens** → **Generate new token**.
2. Nombre: `panel web`. Expiración: 1 año. Repository access: **Only select repositories** → `plumasyboligrafos`.
3. Permissions → Repository permissions → **Contents: Read and write**.
4. **Generate token**, copie la clave y péguela en el panel. No la comparta con nadie.

## Archivos

- `index.html`: la página.
- `data/productos.json`: los productos (lo edita el panel).
- `fotos/`: fotos del catálogo y de bolígrafos publicitarios.
- `admin/`: el panel de administración.
