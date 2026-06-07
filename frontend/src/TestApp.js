import React from 'react';

function TestApp() {
  return (
    <div style={{ 
      background: 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)',
      minHeight: '100vh',
      display: 'flex',
      justifyContent: 'center',
      alignItems: 'center',
      color: 'white',
      fontSize: '24px'
    }}>
      <div>
        <h1>✅ React App is Working!</h1>
        <p>If you see this, the React app is functioning correctly.</p>
        <p>Current time: {new Date().toLocaleTimeString()}</p>
      </div>
    </div>
  );
}

export default TestApp;
