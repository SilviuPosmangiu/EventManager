import { Link } from 'react-router-dom';
import { useNavigate, useLocation } from 'react-router-dom';
import { useState, useEffect } from 'react';
import { logout, verifyToken } from '../api/auth';

const Navbar = () => {
    const navigate = useNavigate();
    const [user, setUser] = useState(null);
    const [isAuthenticated, setIsAuthenticated] = useState(false);

    useEffect(() => {
        const checkAuth = async () => {
            try {
                const response = await verifyToken();
                setUser({
                    id: response.sub,
                    role: response.role
                });
                setIsAuthenticated(true);
            } catch (err) {
                setUser(null);
                setIsAuthenticated(false);
            }
        };

        checkAuth();
    }, []);

    const handleLogout = async (e) => {
        e.preventDefault();
        try {
            await logout();
            setUser(null);
            setIsAuthenticated(false);
            navigate('/');
            window.location.reload();
        }
        catch (err) {
            console.error('Logout failed:', err.response.data.detail || "Unknown error");
            window.alert('Logout failed');
        }
    }


    return (
        <nav>
            <ul>
                <li>
                    <Link to="/">Home</Link>
                </li>
                <li>
                    <Link to="/events">Events</Link>
                </li>
                <li>
                    <Link to="/packets">Packets</Link>
                </li>
                {isAuthenticated ? (
                    user.role === 'admin' ? (
                        <>
                            <li>
                                <Link to="#">User ID: {user?.id} Role: {user?.role}</Link>
                            </li>
                            <li>
                                <Link to="/admin-dashboard">Admin Dashboard</Link>
                            </li>
                            <li>
                                <a href="#" onClick={handleLogout}>Logout</a>
                            </li>
                        </>
                    ) : (
                        <>
                            <li>
                                <Link to="/client-data">User ID: {user?.id} Role: {user?.role}</Link>
                            </li>
                            <li>
                                <Link to="/my-tickets">My Tickets</Link>
                            </li>
                            <li>
                                <a href="#" onClick={handleLogout}>Logout</a>
                            </li>
                        </>
                    )
                ) : (
                    <>
                        <li>
                            <Link to="/login">Login</Link>
                        </li>
                        <li>
                            <Link to="/register"> Register</Link>
                        </li>
                    </>
                )}
            </ul>
        </nav>
    )
}

export default Navbar;
