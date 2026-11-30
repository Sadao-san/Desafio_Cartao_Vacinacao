import { useState, type SubmitEvent } from 'react'
import { criarVacina, excluirVacina, extrairMensagemErro } from '../services/api'
import type { Vacina } from '../types'

type VacinasSectionProps = {
  vacinas: Vacina[]
  onAtualizar: () => Promise<void>
}

export default function VacinasSection({ vacinas, onAtualizar }: VacinasSectionProps) {
  const [nome, setNome] = useState('')
  const [erro, setErro] = useState<string | null>(null)
  const [enviando, setEnviando] = useState(false)

  async function handleSubmit(e: SubmitEvent<HTMLFormElement>) {
    e.preventDefault()
    const nomeLimpo = nome.trim()
    if (!nomeLimpo) return

    setErro(null)
    setEnviando(true)
    try {
      await criarVacina(nomeLimpo)
      setNome('')
      await onAtualizar()
    } catch (err) {
      setErro(extrairMensagemErro(err))
    } finally {
      setEnviando(false)
    }
  }

  async function handleExcluir(vacina: Vacina) {
    if (!window.confirm(`Excluir a vacina "${vacina.nome}"?`)) return
    setErro(null)
    try {
      await excluirVacina(vacina.id)
      await onAtualizar()
    } catch (err) {
      setErro(extrairMensagemErro(err))
    }
  }

  return (
    <section className="card">
      <h2>Vacinas</h2>

      <form onSubmit={handleSubmit} className="form-inline">
        <label htmlFor="input-vacina" className="sr-only">Nome da vacina</label>
        <input
          id="input-vacina"
          type="text"
          placeholder="Ex.: BCG, COVID-19..."
          value={nome}
          onChange={(e) => setNome(e.target.value)}
          required
        />
        <button type="submit" disabled={enviando}>
          {enviando ? 'Salvando...' : 'Cadastrar'}
        </button>
      </form>

      {erro && <p className="erro">{erro}</p>}

      {vacinas.length === 0 ? (
        <p className="vazio">Nenhuma vacina cadastrada.</p>
      ) : (
        <ul className="lista">
          {vacinas.map((v) => (
            <li key={v.id} className="lista-item">
              <span>{v.nome}</span>
              <button type="button" className="btn-perigo" onClick={() => handleExcluir(v)}>
                Excluir
              </button>
            </li>
          ))}
        </ul>
      )}
    </section>
  )
}
