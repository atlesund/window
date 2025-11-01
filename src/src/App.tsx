// /src/src/App.tsx
import DraggableCanvas from '../components/DraggableCanvas';
import './App.css';

function App() {
  return (
    <DraggableCanvas>
      {/* Place tiles here - they'll be draggable */}
      <div style={{
        position: 'absolute',
        left: '500px',
        top: '400px',
        width: '140px',
        height: '140px',
        backgroundColor: '#4a4a4a',
        border: '3px solid #gold',
        borderRadius: '8px',
        display: 'flex',
        alignItems: 'center',
        justifyContent: 'center',
        color: 'white',
        fontSize: '18px',
        fontWeight: 'bold'
      }}>
        Verbs
      </div>
      
      <div style={{
        position: 'absolute',
        left: '700px',
        top: '400px',
        width: '140px',
        height: '140px',
        backgroundColor: '#4a4a4a',
        border: '3px solid silver',
        borderRadius: '8px',
        display: 'flex',
        alignItems: 'center',
        justifyContent: 'center',
        color: 'white',
        fontSize: '18px',
        fontWeight: 'bold'
      }}>
        Adjectives
      </div>
    </DraggableCanvas>
  );
}

export default App;