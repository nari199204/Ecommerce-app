import React from 'react';

const ImageGallery = ({ assets }) => {
  if (!assets?.length) {
    return null;
  }

  return (
    <section className="image-gallery">
      <header className="section-header">
        <div>
          <p className="section-kicker">Lookbook</p>
          <h2>Field notes from 20+ micro-roastery moments</h2>
          <p className="section-subtitle">Powered by the new media microservice with persisted metadata.</p>
        </div>
      </header>
      <div className="gallery-grid">
        {assets.map((asset) => (
          <figure className="image-card" key={asset.slug}>
            <img src={asset.image_url} alt={asset.title} loading="lazy" />
            <figcaption>
              <strong>{asset.title}</strong>
              <p>{asset.description}</p>
              <span>
                {asset.photographer ?? 'Unknown creative'} · {asset.location ?? 'Undisclosed'}
              </span>
            </figcaption>
          </figure>
        ))}
      </div>
    </section>
  );
};

export default ImageGallery;
