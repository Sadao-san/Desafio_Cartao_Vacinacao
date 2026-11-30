import { useState, type SubmitEvent } from 'react'
import { criarUsuario, excluirUsuario, extrairMensagemErro } from '../services/api'
import type { Usuario } from '../types'

type UsuariosSectionProps = {
  usuarios: Usuario[]
  usuarioSelecionadoId: string | null
  onSelecionar: (id: string) => void
  onAtualizar: () => Promise<void>
  onUsuarioExcluido: (id: string) => void
}

export default function UsuariosSection({
  usuarios,
  usuarioSelecionadoId,
  onSelecionar,
  onAtualizar,
  onUsuarioExcluido,
}: UsuariosSectionProps) {
  const [nome, setNome] = useState('')
  const [numeroIdentificacao, setNumeroIdentificacao] = useState('')
  const [erro, setErro] = useState<string | null>(null)
  const [enviando, setEnviando] = useState(false)

  async function handleSubmit(e: SubmitEvent<HTMLFormElement>) {
    e.preventDefault()
    if (!nome.trim() || !numeroIdentificacao.trim()) return

    setErro(null)
    setEnviando(true)
    try {
      const novo = await criarUsuario(nome.trim(), numeroIdentificacao.trim())
      setNome('')
      setNumeroIdentificacao('')
      await onAtualizar()
      onSelecionar(novo.id) // já abre o cartão da pessoa recém-criada!
    } catch (err) {
      setErro(extrairMensagemErro(err))
    } finally {
      setEnviando(false)
    }
  }

  async function handleExcluir(usuario: Usuario) {
    const confirmou = window.confirm(
      `Remover "${usuario.nome}" também excluirá todo o cartão de vacinação e registros associados. Deseja continuar?`,
    )
    if (!confirmou) return

    setErro(null)
    try {
      await excluirUsuario(usuario.id)
      onUsuarioExcluido(usuario.id)
      await onAtualizar()
    } catch (err) {
      setErro(extrairMensagemErro(err))
    }
  }

  return (
    <section className="card">
      <h2>Pessoas</h2>

      <form onSubmit={handleSubmit} className="form-stack">
        <div>
          <label htmlFor="input-usuario">Nome</label>
          <input
            id="input-usuario"
            type="text"
            placeholder="Nome completo"
            value={nome}
            onChange={(e) => setNome(e.target.value)}
            required
          />
        </div>
        <div>
          <label htmlFor="input-numero-identificacao">Identificação (CPF/RG)</label>
          <input
            id="input-numero-identificacao"
            type="text"
            placeholder="Ex.: 12345678900"
            value={numeroIdentificacao}
            onChange={(e) => setNumeroIdentificacao(e.target.value)}
            required
          />
        </div>
        <button type="submit" disabled={enviando}>
          {enviando ? 'Cadastrando...' : 'Cadastrar Pessoa'}
        </button>
      </form>

      {erro && <p className="erro">{erro}</p>}

      {usuarios.length === 0 ? (
        <p className="vazio">Nenhuma pessoa cadastrada.</p>
      ) : (
        <ul className="lista">
          {usuarios.map((u) => {
            const ativo = u.id === usuarioSelecionadoId
            return (
              <li key={u.id} className={`lista-item ${ativo ? 'ativo' : ''}`}>
                <button
                  type="button"
                  className="btn-selecionar"
                  onClick={() => onSelecionar(u.id)}
                >
                  <strong>{u.nome}</strong>
                  <small>{u.numero_identificacao}</small>
                </button>
                <button type="button" className="btn-perigo" onClick={() => handleExcluir(u)}>
                  Excluir
                </button>
              </li>
            )
          })}
        </ul>
      )}
    </section>
  )
}
