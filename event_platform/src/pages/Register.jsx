import { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { register, verifyToken } from '../api/auth';
import { createClient } from '../api/clients';

const Register = () => {
    const [email, setEmail] = useState('');
    const [password, setPassword] = useState('');
    const [error, setError] = useState('');
    const navigate = useNavigate();

    const handleRegister = async (e) => {
        e.preventDefault();
        setError('');
        try {
            let response = await register(email, password);
            response = await verifyToken();
            if (response && response.role === 'client'){
                const newClientData = {
                    email: email,
                    prenume_public: false,
                    nume_public: false,
                    social_public: false
                }
                response = await createClient(newClientData);
            }
            console.log('Registration successful:', response);
            navigate('/');
            window.location.reload();
        }
        catch (err) {
            setError(err.message || 'Registration failed');
            console.error('Registration failed:', err);
        }
    }

    return (
        <div>
            <h1>Register Page</h1>
            <form onSubmit={handleRegister}>
                Email: <input type='email' value={email} onChange={(e) => setEmail(e.target.value)} /><br />
                Password: <input type='password' value={password} onChange={(e) => setPassword(e.target.value)} /><br />
                {error && <p style={{color: 'red'}}>{error}</p>}
                <button type="submit">Register</button>
            </form>
        </div>
    )
}

export default Register;