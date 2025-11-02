async function fetchProducts(category){
  const url = category ? `/api/products?category=${encodeURIComponent(category)}` : '/api/products';
  const res = await fetch(url);
  const data = await res.json();
  const grid = document.getElementById('grid');
  grid.innerHTML = data.map(p => `
    <div class="card">
      <img src="${p.image_url || '/static/img/placeholder.png'}" alt="${p.title}">
      <h4>${p.title}</h4>
      <p class="muted">${p.author || ''}</p>
      <strong>$${p.price.toFixed(0)}</strong>
      <button class="add" data-id="${p.id}">Agregar al carrito</button>
    </div>`).join('');
  bindAddButtons();
}

function bindAddButtons(){
  document.querySelectorAll('.add').forEach(btn => {
    btn.onclick = async () => {
      const id = btn.dataset.id;
      await fetch('/api/cart/add', {method:'POST', headers:{'Content-Type':'application/json'}, body: JSON.stringify({product_id:id, quantity:1})});
      btn.textContent = 'Agregado ✓';
      setTimeout(()=>btn.textContent='Agregar al carrito',1200);
    };
  });
}

window.addEventListener('DOMContentLoaded', () => {
  const chips = document.querySelectorAll('.chip');
  chips.forEach(ch => ch.addEventListener('click', () => fetchProducts(ch.dataset.slug)));
  bindAddButtons();
});
