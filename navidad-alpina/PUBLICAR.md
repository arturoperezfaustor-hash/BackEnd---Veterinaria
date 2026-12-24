# Navidad alpina: cómo publicarla

El archivo de la tarjeta es `navidad-alpina.html`. No hay que instalar nada.

## Opción recomendada: el link que ya existe

El QR (`qr-navidad-alpina.png`) apunta a:

https://claude.ai/artifact/K2H7v23NBzQu9tv2uCUgHd

Ese link ya es público y gratis. Muestra la versión anterior hasta que apruebes
la actualización. Al actualizarla, el link y el QR siguen siendo los mismos.

## Alternativa: Netlify Drop

1. Copia `navidad-alpina.html` en una carpeta nueva y cámbiale el nombre a `index.html`.
2. Entra a https://app.netlify.com/drop y arrastra la carpeta.
3. Crea una cuenta gratis para que el sitio no se borre.
4. Con esta opción el link cambia, así que hay que generar otro QR.

## Cambiar los textos

Al inicio del script, bajo `EDITABLE`, están `VALE` (monto y textos), `MENSAJE`,
`FIRMA`, `NOMBRES` (quiénes reciben un regalo) `OBLINA` (sus frases)
`CARTA` (la cartita final y quiénes firman)
y `VOZ` (lo que dice la voz guía).

## Antes de entregarla

- Los dos regalos abiertos se recuerdan en cada celular. En otro celular o en modo
  incógnito se puede jugar de nuevo.
- Para probar otra vez en Netlify, abre el link con `?reiniciar` al final.
  En el link de Claude eso puede no funcionar: prueba en modo incógnito.
- Escanea el QR con un iPhone y un Android antes de imprimirlo.
- La voz de Oblina está grabada (ElevenLabs, voz "Betty") y viaja dentro del HTML; suena igual en todos los celulares. Si cambias una frase o un nombre, esa frase la dirá la voz del propio celular hasta grabarla de nuevo. En iPhone, quita el modo silencio.
