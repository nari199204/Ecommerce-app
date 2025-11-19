import axios from 'axios';

const API_BASE = import.meta.env.VITE_GATEWAY_URL ?? '/api';

const client = axios.create({
  baseURL: API_BASE,
});

export const fetchProducts = async () => {
  const { data } = await client.get('/products');
  return data.items;
};

export const fetchMediaImages = async (params = {}) => {
  const { data } = await client.get('/media/images', { params });
  return data.items;
};

export const fetchCart = async (userId) => {
  const { data } = await client.get(`/cart/${userId}`);
  return data;
};

export const addToCart = async (userId, sku, quantity) => {
  const { data } = await client.post(`/cart/${userId}/items`, { sku, quantity });
  return data;
};

export const checkout = async (payload) => {
  const { data } = await client.post('/checkout', payload);
  return data;
};
