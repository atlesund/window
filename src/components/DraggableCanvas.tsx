import {useState, MouseEvent, ReactNode} from 'react';


interface DraggableCanvasProps {
    children: ReactNode;
}


function DraggableCanvas({children}: DraggableCanvasProps){

    // States = Special variables managed by React
    // Using const enforces the React pattern
    // const [state, setState] = useState(Initial state)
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
        if(!isDragging)
            return;

        setPosition({
            x: e.clientX - dragStart.x,
            y: e.clientY - dragStart.y
        });
    };


};

export default DraggableCanvas;