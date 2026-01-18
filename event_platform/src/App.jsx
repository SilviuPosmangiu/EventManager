import { BrowserRouter as Router, Routes, Route, Navigate } from 'react-router-dom';
import Login from './pages/Login';
import Home from './pages/Home';
import Register from './pages/Register';
import ClientData from './pages/ClientData';
import UpdateClientData from './pages/UpdateClientData';
import AdminDashboard from './pages/AdminDashboard';
import Events from './pages/Events';
import Packets from './pages/Packets';
import MyTickets from './pages/MyTickets';
import CreateUpdateEvent from './pages/CreateUpdateEvent';
import CreateUpdatePacket from './pages/CreateUpdatePacket';
import Navbar from './components/Navbar';
import './styles/App.css'

function App() {
  return (
    <Router>
      <Navbar />
      <Routes>
        <Route path="*" element={<Navigate to="/" replace />} />
        <Route path="/" element={<Home />} />
        <Route path="/login" element={<Login />} />
        <Route path="/register" element={<Register />} />
        <Route path="/client-data" element={<ClientData />} />
        <Route path='/update-client-data' element={<UpdateClientData />} />
        <Route path='/admin-dashboard' element={<AdminDashboard />} />
        <Route path='/events' element={<Events />} />
        <Route path='/packets' element={<Packets />} />
        <Route path='/my-tickets' element={<MyTickets />} />
        <Route path='/create-update-event' element={<CreateUpdateEvent />} />
        <Route path='/create-update-event/:eventId' element={<CreateUpdateEvent />} />
        <Route path='/create-update-packet' element={<CreateUpdatePacket />} />
        <Route path='/create-update-packet/:packetId' element={<CreateUpdatePacket />} />
      </Routes>
    </Router>
  );
}

export default App
