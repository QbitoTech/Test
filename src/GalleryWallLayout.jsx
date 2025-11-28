import React, { useState } from 'react';
import { Move, Palette } from 'lucide-react';

const GalleryWallLayout = () => {
  const WALL_WIDTH_FT = 6.5;
  const WALL_HEIGHT_FT = 4;
  const SCALE = 80; // pixels per foot
  
  const wallWidthPx = WALL_WIDTH_FT * SCALE;
  const wallHeightPx = WALL_HEIGHT_FT * SCALE;

  // Frame dimensions in inches, converted to pixels
  const inchToPx = (inches) => (inches / 12) * SCALE;
  
  const initialFrames = [
    { id: 1, width: 14, height: 11, x: 30, y: 20, label: '11×14" H', matSize: 2 },
    { id: 2, width: 14, height: 11, x: 180, y: 20, label: '11×14" H', matSize: 2 },
    { id: 3, width: 11, height: 14, x: 380, y: 20, label: '11×14" V', matSize: 2 },
    { id: 4, width: 16, height: 12, x: 30, y: 150, label: '12×16" H', matSize: 2 },
    { id: 5, width: 8, height: 10, x: 180, y: 150, label: '8×10" V', matSize: 1.5 },
    { id: 6, width: 12, height: 16, x: 330, y: 140, label: '12×16" V', matSize: 2 },
    { id: 7, width: 8, height: 10, x: 180, y: 240, label: '8×10" V', matSize: 1.5 },
    { id: 8, width: 11, height: 14, x: 280, y: 150, label: '11×14" V', matSize: 2 },
    { id: 9, width: 14, height: 11, x: 330, y: 20, label: '11×14" H', matSize: 2 },
    { id: 10, width: 14, height: 11, x: 30, y: 100, label: '11×14" H', matSize: 2 },
    { id: 11, width: 14, height: 11, x: 200, y: 100, label: '11×14" H', matSize: 2 },
    { id: 12, width: 14, height: 11, x: 370, y: 100, label: '11×14" H', matSize: 2 },
    { id: 13, width: 10, height: 8, x: 450, y: 50, label: '8×10" H', matSize: 1.5 },
    { id: 14, width: 10, height: 8, x: 450, y: 120, label: '8×10" H', matSize: 1.5 },
    { id: 15, width: 16, height: 12, x: 200, y: 200, label: '12×16" H', matSize: 2 },
    { id: 16, width: 16, height: 12, x: 30, y: 250, label: '12×16" H', matSize: 2 },
  ];

  const wallColors = [
    { name: 'White', value: '#f5f5f5' },
    { name: 'Light Gray', value: '#e5e7eb' },
    { name: 'Warm White', value: '#faf8f3' },
    { name: 'Sage Green', value: '#d4e5d4' },
    { name: 'Light Blue', value: '#dbe9f4' },
    { name: 'Beige', value: '#f5f0e8' },
    { name: 'Charcoal', value: '#4a5568' },
    { name: 'Navy', value: '#2c3e5c' },
  ];

  const matColors = [
    { name: 'White', value: '#ffffff' },
    { name: 'Cream', value: '#faf7f0' },
    { name: 'Light Gray', value: '#e8e8e8' },
    { name: 'Black', value: '#1a1a1a' },
  ];

  const [frames, setFrames] = useState(initialFrames);
  const [draggedFrame, setDraggedFrame] = useState(null);
  const [offset, setOffset] = useState({ x: 0, y: 0 });
  const [wallColor, setWallColor] = useState('#f5f5f5');
  const [matColor, setMatColor] = useState('#ffffff');
  const [showMats, setShowMats] = useState(true);

  const handleMouseDown = (e, frame) => {
    const rect = e.currentTarget.getBoundingClientRect();
    setDraggedFrame(frame.id);
    setOffset({
      x: e.clientX - rect.left,
      y: e.clientY - rect.top
    });
  };

  const handleMouseMove = (e) => {
    if (draggedFrame === null) return;
    
    const container = document.getElementById('wall-container');
    if (!container) return;
    const rect = container.getBoundingClientRect();
    
    const newX = e.clientX - rect.left - offset.x;
    const newY = e.clientY - rect.top - offset.y;

    setFrames((prev) =>
      prev.map((frame) =>
        frame.id === draggedFrame
          ? {
              ...frame,
              x: Math.max(0, Math.min(newX, wallWidthPx - inchToPx(frame.width))),
              y: Math.max(0, Math.min(newY, wallHeightPx - inchToPx(frame.height))),
            }
          : frame
      )
    );
  };

  const handleMouseUp = () => {
    setDraggedFrame(null);
  };

  return (
    <div className="w-full max-w-6xl mx-auto p-6 bg-gray-50">
      <div className="mb-6">
        <h2 className="text-2xl font-bold mb-2">Gallery Wall Layout Designer</h2>
        <p className="text-gray-600 mb-4">Wall Size: 6.5ft × 4ft | Drag frames to arrange</p>
        
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4 mb-4">
          <div className="bg-blue-50 border border-blue-200 rounded p-3 text-sm">
            <p className="font-semibold mb-1">Frame Sizes (16 total):</p>
            <p>• Six 11×14" horizontal • Two 11×14" vertical</p>
            <p>• Three 12×16" horizontal • One 12×16" vertical</p>
            <p>• Two 8×10" horizontal • Two 8×10" vertical</p>
          </div>

          <div className="bg-purple-50 border border-purple-200 rounded p-3">
            <div className="flex items-center gap-2 mb-2">
              <Palette className="w-4 h-4" />
              <span className="font-semibold text-sm">Customization</span>
            </div>
            <div className="flex items-center gap-2 mb-2">
              <input
                type="checkbox"
                id="showMats"
                checked={showMats}
                onChange={(e) => setShowMats(e.target.checked)}
                className="w-4 h-4"
              />
              <label htmlFor="showMats" className="text-sm">Show Mats</label>
            </div>
          </div>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          <div className="bg-white border border-gray-200 rounded p-3">
            <p className="font-semibold text-sm mb-2">Wall Color:</p>
            <div className="grid grid-cols-4 gap-2">
              {wallColors.map((color) => (
                <button
                  key={color.name}
                  onClick={() => setWallColor(color.value)}
                  className={`h-10 rounded border-2 transition-all ${
                    wallColor === color.value ? 'border-blue-500 scale-105' : 'border-gray-300'
                  }`}
                  style={{ backgroundColor: color.value }}
                  title={color.name}
                />
              ))}
            </div>
          </div>

          {showMats && (
            <div className="bg-white border border-gray-200 rounded p-3">
              <p className="font-semibold text-sm mb-2">Mat Color:</p>
              <div className="grid grid-cols-4 gap-2">
                {matColors.map((color) => (
                  <button
                    key={color.name}
                    onClick={() => setMatColor(color.value)}
                    className={`h-10 rounded border-2 transition-all ${
                      matColor === color.value ? 'border-blue-500 scale-105' : 'border-gray-300'
                    }`}
                    style={{ backgroundColor: color.value }}
                    title={color.name}
                  />
                ))}
              </div>
            </div>
          )}
        </div>
      </div>

      <div className="bg-white p-8 rounded-lg shadow-lg overflow-auto">
        <div
          id="wall-container"
          className="relative border-4 border-gray-800"
          style={{ 
            width: `${wallWidthPx}px`, 
            height: `${wallHeightPx}px`,
            backgroundColor: wallColor,
            backgroundImage: 'radial-gradient(circle, rgba(0,0,0,0.05) 1px, transparent 1px)',
            backgroundSize: '20px 20px'
          }}
          onMouseMove={handleMouseMove}
          onMouseUp={handleMouseUp}
          onMouseLeave={handleMouseUp}
        >
          {/* Center guidelines */}
          <div className="absolute top-0 bottom-0 left-1/2 w-px bg-red-400 opacity-20" />
          <div className="absolute left-0 right-0 top-1/2 h-px bg-red-400 opacity-20" />
          
          {frames.map((frame) => {
            const frameWidthPx = inchToPx(frame.width);
            const frameHeightPx = inchToPx(frame.height);
            const matWidthPx = inchToPx(frame.matSize);
            
            return (
              <div
                key={frame.id}
                className="absolute border-4 border-gray-800 bg-white shadow-lg cursor-move hover:border-blue-600 transition-colors"
                style={{
                  width: `${frameWidthPx}px`,
                  height: `${frameHeightPx}px`,
                  left: `${frame.x}px`,
                  top: `${frame.y}px`,
                  userSelect: 'none'
                }}
                onMouseDown={(e) => handleMouseDown(e, frame)}
              >
                {showMats && (
                  <div
                    className="absolute inset-0 m-1 flex items-center justify-center"
                    style={{ backgroundColor: matColor }}
                  >
                    <div
                      className="bg-gray-300"
                      style={{
                        width: `${frameWidthPx - matWidthPx * 2}px`,
                        height: `${frameHeightPx - matWidthPx * 2}px`,
                      }}
                    />
                  </div>
                )}
                {!showMats && (
                  <div className="absolute inset-0 m-1 bg-gray-300 flex items-center justify-center">
                    <Move className="w-5 h-5 text-gray-500" />
                  </div>
                )}
                <div className="absolute inset-0 flex items-center justify-center pointer-events-none">
                  <span className="text-xs font-semibold text-gray-700 bg-white bg-opacity-70 px-2 py-1 rounded">
                    {frame.label}
                  </span>
                </div>
              </div>
            );
          })}
        </div>
      </div>

      <div className="mt-4 text-sm text-gray-600 text-center">
        <p>Drag frames to arrange • Toggle mats on/off • Choose wall and mat colors</p>
      </div>
    </div>
  );
};

export default GalleryWallLayout;
