import { useState, useEffect } from 'react';
import 'bootstrap/dist/css/bootstrap.min.css';

interface User {
  id?: number;
  name: string;
  email: string;
  preferences: string[];
  affiliate: boolean;
}

interface FormData {
  name: string;
  email: string;
  preferences: string;
  affiliate: boolean;
}

const UserManagement = () => {
  const [users, setUsers] = useState<User[]>([]);
  const [formData, setFormData] = useState<FormData>({
    name: '',
    email: '',
    preferences: '',
    affiliate: false
  });
  const [loading, setLoading] = useState(false);
  const [loadingUsers, setLoadingUsers] = useState(false);
  const [message, setMessage] = useState<{ type: 'success' | 'error', text: string } | null>(null);
  const [errors, setErrors] = useState<{ [key: string]: string }>({});

  // Cargar usuarios al montar el componente
  useEffect(() => {
    fetchUsers();
  }, []);

  const fetchUsers = async () => {
    setLoadingUsers(true);
    try {
      const response = await fetch('http://localhost:8000/api/users/');
      if (!response.ok) {
        throw new Error('Error al cargar usuarios');
      }
      const data = await response.json();
      console.log('Respuesta del backend:', data); // Para debug
      setUsers(Array.isArray(data) ? data : data.users || []);
    } catch (error) {
      setMessage({ type: 'error', text: 'Error al cargar la lista de usuarios' });
    } finally {
      setLoadingUsers(false);
    }
  };

  const validateForm = (): boolean => {
    const newErrors: { [key: string]: string } = {};
    
    if (!formData.name.trim()) {
      newErrors.name = 'El nombre es requerido';
    }
    
    if (!formData.email.trim()) {
      newErrors.email = 'El email es requerido';
    } else if (!/\S+@\S+\.\S+/.test(formData.email)) {
      newErrors.email = 'El email no es válido';
    }
    
    setErrors(newErrors);
    return Object.keys(newErrors).length === 0;
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    
    if (!validateForm()) {
      return;
    }

    setLoading(true);
    setMessage(null);

    try {
      const userData = {
        name: formData.name.trim(),
        email: formData.email.trim(),
        preferences: formData.preferences 
          ? formData.preferences.split(',').map(p => p.trim()).filter(p => p)
          : [],
        affiliate: formData.affiliate
      };

      const response = await fetch('http://localhost:8000/api/users/', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify(userData)
      });

      if (!response.ok) {
        const errorData = await response.json().catch(() => ({}));
        if (errorData.error) {
          throw new Error(typeof errorData.error === 'string' ? errorData.error : 'Error de validación');
        }
        throw new Error('Error al crear usuario');
      }

      setMessage({ type: 'success', text: 'Usuario creado exitosamente' });
      setFormData({ name: '', email: '', preferences: '', affiliate: false });
      setErrors({});
      
      // Actualizar lista de usuarios
      await fetchUsers();
      
    } catch (error) {
      const errorMessage = error instanceof Error ? error.message : 'Error al crear el usuario. Verifique la conexión con el servidor.';
      setMessage({ type: 'error', text: errorMessage });
    } finally {
      setLoading(false);
    }
  };

  const handleInputChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    const { name, value, type, checked } = e.target;
    setFormData(prev => ({
      ...prev,
      [name]: type === 'checkbox' ? checked : value
    }));
    
    // Limpiar errores al escribir
    if (errors[name]) {
      setErrors(prev => ({ ...prev, [name]: '' }));
    }
  };

  return (
    <div className="container-fluid py-4">
      <div className="row">
        {/* FORMULARIO - Tercio superior */}
        <div className="col-12 mb-4">
          <div className="card shadow-sm">
            <div className="card-header bg-primary text-white">
              <h4 className="mb-0">Crear Nuevo Usuario</h4>
            </div>
            <div className="card-body">
              {message && (
                <div className={`alert alert-${message.type === 'success' ? 'success' : 'danger'} alert-dismissible fade show`} role="alert">
                  {message.text}
                  <button 
                    type="button" 
                    className="btn-close" 
                    onClick={() => setMessage(null)}
                  ></button>
                </div>
              )}

              <form onSubmit={handleSubmit}>
                <div className="row">
                  <div className="col-md-6 mb-3">
                    <label htmlFor="name" className="form-label">Nombre *</label>
                    <input
                      type="text"
                      className={`form-control ${errors.name ? 'is-invalid' : ''}`}
                      id="name"
                      name="name"
                      value={formData.name}
                      onChange={handleInputChange}
                      placeholder="Ingrese el nombre"
                    />
                    {errors.name && <div className="invalid-feedback">{errors.name}</div>}
                  </div>

                  <div className="col-md-6 mb-3">
                    <label htmlFor="email" className="form-label">Email *</label>
                    <input
                      type="email"
                      className={`form-control ${errors.email ? 'is-invalid' : ''}`}
                      id="email"
                      name="email"
                      value={formData.email}
                      onChange={handleInputChange}
                      placeholder="ejemplo@correo.com"
                    />
                    {errors.email && <div className="invalid-feedback">{errors.email}</div>}
                  </div>

                  <div className="col-md-8 mb-3">
                    <label htmlFor="preferences" className="form-label">Preferencias</label>
                    <input
                      type="text"
                      className="form-control"
                      id="preferences"
                      name="preferences"
                      value={formData.preferences}
                      onChange={handleInputChange}
                      placeholder="Deportes, Música, Lectura (separado por comas)"
                    />
                    <div className="form-text">Separe las preferencias con comas</div>
                  </div>

                  <div className="col-md-4 mb-3 d-flex align-items-end">
                    <div className="form-check">
                      <input
                        className="form-check-input"
                        type="checkbox"
                        id="affiliate"
                        name="affiliate"
                        checked={formData.affiliate}
                        onChange={handleInputChange}
                      />
                      <label className="form-check-label" htmlFor="affiliate">
                        Usuario Afiliado
                      </label>
                    </div>
                  </div>

                  <div className="col-12">
                    <button 
                      type="submit" 
                      className="btn btn-primary btn-lg"
                      disabled={loading}
                    >
                      {loading ? (
                        <>
                          <span className="spinner-border spinner-border-sm me-2" role="status"></span>
                          Creando...
                        </>
                      ) : (
                        'Crear Usuario'
                      )}
                    </button>
                  </div>
                </div>
              </form>
            </div>
          </div>
        </div>

        {/* GRID DE USUARIOS - Dos tercios inferiores */}
        <div className="col-12">
          <div className="card shadow-sm">
            <div className="card-header bg-secondary text-white d-flex justify-content-between align-items-center">
              <h4 className="mb-0">Lista de Usuarios</h4>
              <button 
                className="btn btn-light btn-sm"
                onClick={fetchUsers}
                disabled={loadingUsers}
              >
                {loadingUsers ? (
                  <span className="spinner-border spinner-border-sm" role="status"></span>
                ) : (
                  'Actualizar'
                )}
              </button>
            </div>
            <div className="card-body">
              {loadingUsers ? (
                <div className="text-center py-5">
                  <div className="spinner-border text-primary" role="status">
                    <span className="visually-hidden">Cargando...</span>
                  </div>
                  <p className="mt-2">Cargando usuarios...</p>
                </div>
              ) : users.length === 0 ? (
                <div className="text-center py-5 text-muted">
                  <h5>No hay usuarios registrados</h5>
                  <p>Crea el primer usuario usando el formulario de arriba</p>
                </div>
              ) : (
                <div className="row g-3">
                  {users.map((user) => {
                    const sortedPreferences = user.preferences.sort((a, b) => a.localeCompare(b));
                    
                    return (
                      <div key={user.id} className="col-sm-6 col-md-4 col-lg-3">
                        <div 
                          className={`card h-100 ${user.affiliate ? 'border-success' : 'border-secondary'}`}
                          style={{
                            backgroundColor: user.affiliate ? '#d4edda' : '#f8f9fa',
                            borderWidth: '2px'
                          }}
                        >
                          <div className="card-body d-flex flex-column">
                            <h6 className="card-title fw-bold text-dark">
                              {user.name}
                            </h6>
                            
                            <p className="card-text mb-2">
                              <a 
                                href={`mailto:${user.email}`}
                                className="text-decoration-none fw-medium"
                                style={{ color: user.affiliate ? '#155724' : '#495057' }}
                              >
                                {user.email}
                              </a>
                            </p>

                            {sortedPreferences.length > 0 && (
                              <div className="mb-2">
                                <small className="text-muted d-block mb-1">Preferencias:</small>
                                <div className="d-flex flex-wrap gap-1">
                                  {sortedPreferences.map((pref, index) => (
                                    <span 
                                      key={index}
                                      className={`badge ${user.affiliate ? 'bg-success' : 'bg-secondary'} text-white`}
                                      style={{ fontSize: '0.75rem' }}
                                    >
                                      {pref}
                                    </span>
                                  ))}
                                </div>
                              </div>
                            )}

                            <div className="mt-auto">
                              <span 
                                className={`badge ${user.affiliate ? 'bg-success' : 'bg-secondary'} text-white`}
                              >
                                {user.affiliate ? 'Afiliado' : 'No Afiliado'}
                              </span>
                            </div>
                          </div>
                        </div>
                      </div>
                    );
                  })}
                </div>
              )}
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

export default UserManagement;