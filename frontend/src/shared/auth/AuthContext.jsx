import { createContext, useContext, useEffect, useState } from 'react'

import { api, getStoredSessionId, setStoredSessionId } from '../api/client.js'
import { endSession, getRoles, getUser, login as loginRequest } from '../../modules/identity/services/identityApi.js'

const AuthContext = createContext(null)

export function AuthProvider({ children }) {
  const [session, setSession] = useState(null)
  const [user, setUser] = useState(null)
  const [loading, setLoading] = useState(true)

  async function loadUserProfile(userId) {
    const [profile, roles] = await Promise.all([getUser(userId), getRoles()])
    const role = roles.find((item) => item.id === profile.role_id)
    return { ...profile, role_code: role?.code ?? 'UNKNOWN' }
  }

  useEffect(() => {
    const stored = getStoredSessionId()
    if (stored) {
      setSession({ id: stored })
      api('/identity/users/me').then((profile) => loadUserProfile(profile.id)).then(setUser).catch(() => {
        setStoredSessionId(null)
        setSession(null)
      }).finally(() => setLoading(false))
    } else {
      setLoading(false)
    }
  }, [])

  async function login(email, password) {
    const result = await loginRequest({ email, password })
    setStoredSessionId(result.id)
    setSession({ id: result.id, user_id: result.user_id })
    const profile = await loadUserProfile(result.user_id)
    setUser(profile)
    return result
  }

  function logout() {
    const sid = getStoredSessionId()
    if (sid) {
      endSession(sid).catch((endError) => {
        console.error('AuthContext: error al cerrar sesión en backend', endError)
      })
    }
    setStoredSessionId(null)
    setSession(null)
    setUser(null)
  }

  return (
    <AuthContext.Provider value={{ session, user, loading, login, logout }}>
      {children}
    </AuthContext.Provider>
  )
}

export function useAuth() {
  const ctx = useContext(AuthContext)
  if (!ctx) throw new Error('useAuth debe usarse dentro de AuthProvider')
  return ctx
}
