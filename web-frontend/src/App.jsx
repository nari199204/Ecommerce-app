import React, { useEffect, useState } from 'react';
import ProductGrid from './components/ProductGrid.jsx';
import ImageGallery from './components/ImageGallery.jsx';
import CartDrawer from './components/CartDrawer.jsx';
import { fetchProducts, fetchMediaImages, fetchCart, addToCart, checkout } from './lib/api.js';

const DEFAULT_USER = 'usr-maya';

const App = () => {
  const [products, setProducts] = useState([]);
  const [gallery, setGallery] = useState([]);
  const [cart, setCart] = useState({ items: [], subtotal: 0, currency: 'USD' });
  const [cartOpen, setCartOpen] = useState(false);
  const [loading, setLoading] = useState(false);
  const [toast, setToast] = useState(null);

  useEffect(() => {
    const bootstrap = async () => {
      const [catalogItems, cartState, galleryItems] = await Promise.all([
        fetchProducts(),
        fetchCart(DEFAULT_USER),
        fetchMediaImages({ limit: 60 }),
      ]);
      setProducts(catalogItems);
      setCart(cartState);
      setGallery(galleryItems);
    };
    bootstrap().catch((err) => console.error(err));
  }, []);

  const handleAdd = async (product) => {
    setLoading(true);
    try {
      const updated = await addToCart(DEFAULT_USER, product.sku, 1);
      setCart(updated);
      setToast(`${product.name} added to cart`);
      setCartOpen(true);
    } catch (err) {
      setToast(err?.response?.data?.detail ?? 'Unable to add item');
    } finally {
      setLoading(false);
    }
  };

  const handleCheckout = async () => {
    setLoading(true);
    try {
      const result = await checkout({ user_id: DEFAULT_USER, card_last4: '4242' });
      setCart({ items: [], subtotal: 0, currency: 'USD' });
      setToast(`Order ${result.order.id} confirmed!`);
    } catch (err) {
      setToast(err?.response?.data?.detail ?? 'Checkout failed');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="app-shell">
      <header>
        <div>
          <h1>Neo Microshop</h1>
          <p>Modern specialty coffee gear, powered by microservices.</p>
        </div>
        <button className="cart-toggle" onClick={() => setCartOpen((v) => !v)}>
          Cart · {cart?.items?.length ?? 0}
        </button>
      </header>

      {toast && (
        <div className="status-pill" style={{ marginBottom: '1.5rem' }}>
          {toast}
        </div>
      )}

      <ProductGrid products={products} onAdd={handleAdd} />
      <ImageGallery assets={gallery} />
      <CartDrawer visible={cartOpen} cart={cart} onCheckout={handleCheckout} loading={loading} />
    </div>
  );
};

export default App;
