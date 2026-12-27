// Desde el test, el correo o el escaneo se abre la V5; la web sigue con la muestra normal.
if (/[?&]ver=(test|correo|hoy)(&|$)/.test(location.search)) location.replace('/app-prueba' + location.search + location.hash);
