import React from 'react';
import ReactDOM from 'react-dom/client';
import GalleryWallLayout from './GalleryWallLayout';
import './index.css';

const root = ReactDOM.createRoot(document.getElementById('root'));
root.render(
  <React.StrictMode>
    <div className="min-h-screen bg-slate-100 p-6">
      <GalleryWallLayout />
    </div>
  </React.StrictMode>
);
