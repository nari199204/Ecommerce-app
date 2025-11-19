import React from 'react';

const ProductGrid = ({ products, onAdd }) => (
  <section className="product-grid">
    {products.map((product) => (
      <article className="card" key={product.sku}>
        <img src={product.image_url} alt={product.name} loading="lazy" />
        <div>
          <p className="status-pill">{product.category}</p>
          <h3>{product.name}</h3>
          <p>{product.description}</p>
        </div>
        <strong>${product.price.toFixed(2)}</strong>
        <button className="checkout-btn" onClick={() => onAdd(product)}>
          Add to cart
        </button>
      </article>
    ))}
  </section>
);

export default ProductGrid;
