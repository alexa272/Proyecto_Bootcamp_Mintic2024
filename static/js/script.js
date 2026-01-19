/** Elementos del slider */

const slider = document.querySelector("#slider");
let sliderSection = document.querySelectorAll(".slider__section");
let sliderSectionLast = sliderSection[sliderSection.length -1];

const btnLeft = document.querySelector("#btn_left");
const btnRight = document.querySelector("#btn_right");

slider.insertAdjacentElement('afterbegin', sliderSectionLast);

function Next(){
    let sliderSectionFirst = document.querySelectorAll(".slider__section")[0];
    slider.style.marginLeft = "-200%";
    slider.style.transition = "all 0.5s";
    setTimeout(function(){
        slider.style.transition = "none";
        slider.insertAdjacentElement('beforeend', sliderSectionFirst);
        slider.style.marginLeft = "-100%";
    }, 500);
}

btnRight.addEventListener('click', function(){
    Next();
});

function Prev(){
    let sliderSection = document.querySelectorAll(".slider__section");
    let sliderSectionLast = sliderSection[sliderSection.length -1];
    slider.style.marginLeft = "0";
    slider.style.transition = "all 0.5s";
    setTimeout(function(){
        slider.style.transition = "none";
        slider.insertAdjacentElement('afterbegin', sliderSectionLast);
        slider.style.marginLeft = "-100%";
    }, 500);
}

btnLeft.addEventListener('click', function(){
    Prev();
});

//Slider infinito

setInterval(function() {
    Next();
}, 5000);

const boton = document.querySelector('.btnEnc'); // Asegurarse de usar un punto antes del nombre de la clase
const filas2 = document.getElementsByClassName('fila2');

const colores = ['LightYellow', 'LemonChiffon', 'DarkKhaki', 'SeaGreen', 'PaleGreen'];

function cambiarColor() {
  const indice = parseInt(Math.random() * colores.length);
  // Seleccionar el primer elemento con la clase "fila2" (ajusta si tienes múltiples)
  filas2[0].style.backgroundColor = colores[indice];
}

boton.addEventListener('click', cambiarColor);




