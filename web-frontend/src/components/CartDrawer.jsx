import React from 'react';

const CartDrawer = ({ visible, cart, onCheckout, loading }) => {
  if (!visible) return null;

  const items = cart?.items ?? [];
  const subtotal = cart?.subtotal ?? 0;

  return (
    <aside className="cart-panel">
      <header>
        <h3>Your cart</h3>
        <span>{items.length} items</span>
      </header>
      <div style={{ flex: 1, overflowY: 'auto', display: 'flex', flexDirection: 'column', gap: '1rem' }}>
        {items.length === 0 && <p>Nothing here yet. Add a product to get started.</p>}
        {items.map((item) => (
          <div key={item.sku} className="cart-line">
            <span>
              {item.name} × {item.quantity}
            </span>
            <strong>${(item.price * item.quantity).toFixed(2)}</strong>
          </div>
        ))}
      </div>
      <div>
        <div className="cart-line">
          <span>Subtotal</span>
          <strong>${subtotal.toFixed(2)}</strong>
        </div>
        <button className="checkout-btn" onClick={onCheckout} disabled={loading || items.length === 0}>
          {loading ? 'Processing…' : 'Checkout'}
        </button>
      </div>
    </aside>
  );
};

export default CartDrawer;
