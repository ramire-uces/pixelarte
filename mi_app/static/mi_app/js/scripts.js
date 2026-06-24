document.addEventListener('DOMContentLoaded', function () {
    const form = document.querySelector('#contact-form');

    if (!form) {
        return;
    }

    form.addEventListener('submit', function (event) {
        limpiarErrores(form);

        const nombre = form.querySelector('[name="nombre"]');
        const email = form.querySelector('[name="email"]');
        const asunto = form.querySelector('[name="asunto"]');
        const mensaje = form.querySelector('[name="mensaje"]');

        let formularioValido = true;

        if (!nombre.value.trim()) {
            mostrarError(nombre, 'Ingresá tu nombre.');
            formularioValido = false;
        } else if (/\d/.test(nombre.value)) {
            mostrarError(nombre, 'El nombre no debe contener números.');
            formularioValido = false;
        }

        if (!email.value.trim()) {
            mostrarError(email, 'Ingresá tu correo electrónico.');
            formularioValido = false;
        } else if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email.value)) {
            mostrarError(email, 'Ingresá un correo electrónico válido.');
            formularioValido = false;
        }

        if (!asunto.value.trim()) {
            mostrarError(asunto, 'Ingresá el asunto.');
            formularioValido = false;
        } else if (asunto.value.trim().length < 4) {
            mostrarError(asunto, 'El asunto debe tener al menos 4 caracteres.');
            formularioValido = false;
        }

        if (!mensaje.value.trim()) {
            mostrarError(mensaje, 'Ingresá el mensaje.');
            formularioValido = false;
        } else if (mensaje.value.trim().length < 10) {
            mostrarError(mensaje, 'El mensaje debe tener al menos 10 caracteres.');
            formularioValido = false;
        }

        if (!formularioValido) {
            event.preventDefault();
        }
    });
});

function mostrarError(campo, texto) {
    const error = document.createElement('p');
    error.className = 'js-error';
    error.textContent = texto;
    campo.insertAdjacentElement('afterend', error);
}

function limpiarErrores(form) {
    form.querySelectorAll('.js-error').forEach(function (error) {
        error.remove();
    });
}
