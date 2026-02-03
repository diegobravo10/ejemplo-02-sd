// ✅ En K8s NO puedes llamar directo a "product-service:8000" desde el navegador.
// Solución fácil para práctica: el frontend llama a rutas /api/... y Nginx las proxyea.
// Pero para mantenerlo simple SIN Nginx config extra:
// usaremos NodePort por separado o port-forward.
//
// Para EXAMEN: lo más simple es usar port-forward:
// product: localhost:8001, order: localhost:8002
//
// Ajusta estos URLs según cómo lo expongas:
const PRODUCT_URL = "http://localhost:8001/products";
const ORDER_URL   = "http://localhost:8002/orders";

async function addProduct() {
  const name = document.getElementById("pname").value.trim();
  const price = parseFloat(document.getElementById("pprice").value);

  if (!name || !price || price <= 0) return alert("Producto inválido");

  await fetch(PRODUCT_URL, {
    method: "POST",
    headers: {"Content-Type": "application/json"},
    body: JSON.stringify({ name, price })
  });

  document.getElementById("pname").value = "";
  document.getElementById("pprice").value = "";
  loadProducts();
}

async function loadProducts() {
  const res = await fetch(PRODUCT_URL);
  const data = await res.json();

  const ul = document.getElementById("products");
  ul.innerHTML = data.map(p => `
    <li>
      <span>${p.name}</span>
      <span class="badge">$${Number(p.price).toFixed(2)}</span>
    </li>
  `).join("");
}

async function addOrder() {
  const product = document.getElementById("oproduct").value.trim();
  const quantity = parseInt(document.getElementById("oqty").value);

  if (!product || !quantity || quantity <= 0) return alert("Orden inválida");

  await fetch(ORDER_URL, {
    method: "POST",
    headers: {"Content-Type": "application/json"},
    body: JSON.stringify({ product, quantity })
  });

  document.getElementById("oproduct").value = "";
  document.getElementById("oqty").value = "";
  loadOrders();
}

async function loadOrders() {
  const res = await fetch(ORDER_URL);
  const data = await res.json();

  const ul = document.getElementById("orders");
  ul.innerHTML = data.map(o => `
    <li>
      <span>#${o.id} - ${o.product}</span>
      <span class="badge">x${o.quantity}</span>
    </li>
  `).join("");
}

loadProducts();
loadOrders();
