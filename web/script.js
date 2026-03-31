let cart = [0, 0];

function changeQty(id, delta) {
  cart[id] += delta;
  if (cart[id] < 0) cart[id] = 0;

  document.getElementById("qty" + id).innerText = cart[id];
  updateCart();
}

function updateCart() {
  let total = cart.reduce((a, b) => a + b, 0);
  document.getElementById("cartCount").innerText = total;
}

function sendOrder() {
  let text = "Заказ:\n";
  if (cart[0] > 0) text += "Ягоды: " + cart[0] + "\n";
  if (cart[1] > 0) text += "Виноград: " + cart[1];

  Telegram.WebApp.sendData(text);
}