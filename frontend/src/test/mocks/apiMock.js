import { vi } from 'vitest'

export function createMockApi() {
  return vi.fn()
}

export function createResolvedApi(value) {
  return vi.fn().mockResolvedValue(value)
}

export function createApiError(status, detail) {
  const err = new Error(detail)
  err.status = status
  err.detail = detail
  return err
}
