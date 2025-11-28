const cart_button = document.getElementById("cart-button");
const cart_container = document.querySelector(".cart-container");
const close_cart = document.getElementById("hidecart")



const show_cart = function() {
    cart_container.classList.add("visible");
    cart_container.onclick = function(e) {
        if (e.target === cart_container) {
            hide_cart();
        }
    };
};
const hide_cart = function() {
    cart_container.classList.add("hide");
    setTimeout(()=>{
        cart_container.classList.remove("visible");
        cart_container.classList.remove("hide");
    },500);
};

close_cart.addEventListener("click", () => {
    hide_cart();
});

const message = document.querySelector(".message")

setTimeout(() => {
    message.classList.add("visible");
    setTimeout(() => {
        message.classList.remove("visible");
    }, 3000);
}, 1200);