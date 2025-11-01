import {useState, MouseEvent, ReactNode} from 'react';


// If someone uses <DraggableCanvasProps></...> they must pass the children as React elements
interface DraggableCanvasProps {
    children: ReactNode;
}


function DraggableCanvas({children}: DraggableCanvasProps){

    // const [state, setState] = useState(Initial state)
    // States = Special variables managed by React
    // Using const enforces the React pattern
    // Using setState re-runs the component function and updates the DOM
    const [position, setPosition] = useState({x:0, y:0});
    const [isDragging, setIsDragging] = useState(false);
    const [dragStart, setDragStart] = useState({x:0, y:0});

    // Event handler functions
    const handleMouseDown = (e: MouseEvent<HTMLDivElement>) => {
        setIsDragging(true);
        setDragStart({
            x: e.clientX - position.x,
            y: e.clientY - position.y
        });
    };

    const handleMouseMove = (e: MouseEvent<HTMLDivElement>) => {
        if(!isDragging) return;
    
        // Calculate desired position
        const newX = e.clientX - dragStart.x;
        const newY = e.clientY - dragStart.y;
    
        // Get viewport dimensions
        const viewportWidth = window.innerWidth;
        const viewportHeight = window.innerHeight;
    
        // Canvas dimensions (must match your canvas size)
        const canvasWidth = 3000;
        const canvasHeight = 3000;
    
        // Apply boundaries
        // Max: 0 (canvas top-left at viewport top-left)
        // Min: -(canvasSize - viewportSize) (canvas bottom-right at viewport bottom-right)
        const clampedX = Math.min(0, Math.max(-(canvasWidth - viewportWidth), newX));
        const clampedY = Math.min(0, Math.max(-(canvasHeight - viewportHeight), newY));
    
        setPosition({
            x: clampedX,
            y: clampedY
        });
    };

    const handleMouseUp = () => {
        setIsDragging(false);
    };

  // JSX: looks like HTML, but it's JavaScript
  // This gets compiled to React.createElement() calls
  return (
    <div 
      style={{
        width: '100vw',
        height: '100vh',
        overflow: 'hidden',
        cursor: isDragging ? 'grabbing' : 'grab',
        position: 'relative',
        backgroundColor: '#2a2a2a'
      }}
      onMouseDown={handleMouseDown}
      onMouseMove={handleMouseMove}
      onMouseUp={handleMouseUp}
      onMouseLeave={handleMouseUp}
    >
      <div 
        style={{
            transform: `translate(${position.x}px, ${position.y}px)`,
            position: 'absolute',
            width: '3000px',
            height: '3000px',
            backgroundImage: `
            radial-gradient(circle, rgba(100, 100, 100, 0.3) 1px, transparent 1px),
            linear-gradient(rgba(60, 60, 60, 0.3) 1px, transparent 1px),
            linear-gradient(90deg, rgba(60, 60, 60, 0.3) 1px, transparent 1px)
            `,
            backgroundSize: '50px 50px, 50px 50px, 50px 50px'
            }}
      >
        {children}
      </div>
    </div>
  );



};

export default DraggableCanvas;