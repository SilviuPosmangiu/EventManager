import { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import {login} from '../api/auth';

const Login = () => {
    const [email, setEmail] = useState('');
    const [password, setPassword] = useState('');
    const [error, setError] = useState('');
    const navigate = useNavigate();

    const handleLogin = async (e) => {
        e.preventDefault();
        setError('');
        try {
            const response = await login(email, password);
            console.log('Login successful:', response);
            navigate('/');
            window.location.reload();
        } catch (err) {
            setError(err.response?.data?.detail || 'Login failed');
            console.error('Login failed:', err);
        }
    }

    return (
        <div>
            <h1>Login Page</h1>
            <form onSubmit={handleLogin}>
                Email: <input type='email' value={email} onChange={(e) => setEmail(e.target.value)} /><br />
                Password: <input type='password' value={password} onChange={(e) => setPassword(e.target.value)} /><br />
                {error && <p style={{color: 'red'}}>{error}</p>}
                <button type="submit">Login</button>
            </form>
        </div>
    )
}

export default Login;
