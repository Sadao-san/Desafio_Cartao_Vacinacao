import axios from 'axios'
import type {
  CartaoVacinacao,
  CriarVacinacaoPayload,
  Usuario,
  Vacina,
  Vacinacao,
} from '../types'

export const api = axios.create({
  baseURL: import.meta.env.VITE_API_URL || 'http://localhost:8000/api',
})

// Vacinas
export async function listarVacinas(): Promise<Vacina[]> {
  const { data } = await api.get<Vacina[]>('/vacinas/')
  return data
}

export async function criarVacina(nome: string): Promise<Vacina> {
  const { data } = await api.post<Vacina>('/vacinas/', { nome })
  return data
}

export async function excluirVacina(id: string): Promise<void> {
  await api.delete(`/vacinas/${id}/`)
}

// Usuarios
export async function listarUsuarios(): Promise<Usuario[]> {
  const { data } = await api.get<Usuario[]>('/usuarios/')
  return data
}

export async function criarUsuario(
  nome: string,
  numero_identificacao: string,
): Promise<Usuario> {
  const { data } = await api.post<Usuario>('/usuarios/', {
    nome,
    numero_identificacao,
  })
  return data
}

export async function excluirUsuario(id: string): Promise<void> {
  await api.delete(`/usuarios/${id}/`)
}

// Cartao e Vacinacoes
export async function buscarCartao(usuarioId: string): Promise<CartaoVacinacao> {
  const { data } = await api.get<CartaoVacinacao>(`/usuarios/${usuarioId}/cartao/`)
  return data
}

export async function registrarVacinacao(
  payload: CriarVacinacaoPayload,
): Promise<Vacinacao> {
  const { data } = await api.post<Vacinacao>('/vacinacoes/', payload)
  return data
}

export async function excluirVacinacao(id: string): Promise<void> {
  await api.delete(`/vacinacoes/${id}/`)
}

// Erros do DRF
export function extrairMensagemErro(error: unknown): string {
  if (!axios.isAxiosError(error)) {
    return error instanceof Error ? error.message : 'Erro inesperado.'
  }

  const data: unknown = error.response?.data

  if (!data) {
    return 'Não foi possível conectar ao servidor.'
  }

  if (typeof data === 'string') {
    return data
  }

  if (typeof data === 'object') {
    const record = data as Record<string, unknown>

    if (typeof record.detail === 'string') {
      return record.detail
    }

    for (const value of Object.values(record)) {
      if (Array.isArray(value) && typeof value[0] === 'string') {
        return value[0]
      }
      if (typeof value === 'string') {
        return value
      }
    }
  }

  return 'Ocorreu um erro ao processar a requisição.'
}
