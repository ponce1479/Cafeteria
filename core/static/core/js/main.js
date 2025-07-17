document.getElementById('miFormulario').addEventListener('submit', function(e) {
    e.preventDefault(); // Evita que se envíe el formulario directamente

    let valido = true;

    // Limpiar mensajes anteriores
    document.getElementById('error-nombre').textContent = '';
    document.getElementById('error-email').textContent = '';
    document.getElementById('error-mensaje').textContent = '';

    const nombre = document.getElementById('nombre').value.trim();
    const email = document.getElementById('email').value.trim();
    const mensaje = document.getElementById('mensaje').value.trim();

    const regexEmail = /^[^@\s]+@[^@\s]+\.[^@\s]+$/;

    if (nombre === '') {
        document.getElementById('error-nombre').textContent = 'El nombre es obligatorio.';
        valido = false;
    }

    if (email === '') {
        document.getElementById('error-email').textContent = 'El email es obligatorio.';
        valido = false;
    } else if (!regexEmail.test(email)) {
        document.getElementById('error-email').textContent = 'El email no es válido.';
        valido = false;
    }

    if (mensaje === '') {
        document.getElementById('error-mensaje').textContent = 'El mensaje es obligatorio.';
        valido = false;
    }

    if (valido) {
        swal("Buen Trabajo!", "Enviado con éxito!", {
            icon: "success",
        });
        // Aquí podrías enviar los datos, por ejemplo con fetch()
        // this.submit(); // si quieres enviarlo normalmente
    }
});