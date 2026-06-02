import { createContext, useContext, useEffect, useState } from 'react'

import { api, getStoredSessionId, setStoredSessionId } from '../api/client.js'

const AuthContext = createContext(null)

export function AuthProvider({ children }) {
  const [session, setSession] = useState(null)
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const stored = getStoredSessionId()
    if (stored) {
      setSession({ id: stored })
    }
    setLoading(false)
  }, [])

  async function login(email, password) {
    const result = await api('/identity/sessions', {
      method: 'POST',
      body: JSON.stringify({ email, password }),
    })
    setStoredSessionId(result.id)
    setSession({ id: result.id, user_id: result.user_id })
    return result
  }

  function logout() {
    setStoredSessionId(null)
    setSession(null)
  }

  return (
    <AuthContext.Provider value={{ session, loading, login, logout }}>
      {children}
    </AuthContext.Provider>
  )
}

export function useAuth() {
  const ctx = useContext(AuthContext)
  if (!ctx) throw new Error('useAuth debe usarse dentro de AuthProvider')
  return ctx
}
