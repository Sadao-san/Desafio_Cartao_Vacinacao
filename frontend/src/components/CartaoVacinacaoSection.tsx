import { useState, type SubmitEvent } from 'react'
import {
  excluirVacinacao,
  extrairMensagemErro,
  registrarVacinacao,
} from '../services/api'
import {
  type CartaoVacinacao,
  type DoseCodigo,
  type Vacina,
} from '../types'
import { DOSE_OPTIONS } from '../utils/doseOptions'

type CartaoVacinacaoSectionProps = {
  cartao: CartaoVacinacao | null
  carregando: boolean
  vacinas: Vacina[]
  onAtualizarCartao: () => Promise<void>
}

// Evitar fuso horario errado do new Date("YYYY-MM-DD")
function formatarDataBR(isoDate: string): string {
  const [ano, mes, dia] = isoDate.split('-')
  return `${dia}/${mes}/${ano}`
}

function hojeISO(): string {
  const agora = new Date()
  const ano = agora.getFullYear()
  const mes = String(agora.getMonth() + 1).padStart(2, '0')
  const dia = String(agora.getDate()).padStart(2, '0')
  return `${ano}-${mes}-${dia}`
}

export default function CartaoVacinacaoSection({
  cartao,
  carregando,
  vacinas,
  onAtualizarCartao,
}: CartaoVacinacaoSectionProps) {
  const [vacinaId, setVacinaId] = useState('')
  const [dose, setDose] = useState<DoseCodigo>('1_DOSE')
  const [dataAplicacao, setDataAplicacao] = useState(hojeISO)
  const [erro, setErro] = useState<string | null>(null)
  const [enviando, setEnviando] = useState(false)

  if (carregando) {
    return (
      <section className="card">
        <p>Carregando cartão de vacinação...</p>
      </section>
    )
  }

  if (!cartao) {
    return (
      <section className="card">
        <h2>Cartão de Vacinação</h2>
        <p className="vazio">Selecione uma pessoa ao lado para visualizar e gerenciar o cartão.</p>
      </section>
    )
  }

  async function handleSubmit(e: SubmitEvent<HTMLFormElement>) {
    e.preventDefault()
    if (!cartao || !vacinaId) return

    setErro(null)
    setEnviando(true)
    try {
      await registrarVacinacao({
        usuario: cartao.usuario.id,
        vacina: vacinaId,
        dose,
        data_aplicacao: dataAplicacao,
      })
      await onAtualizarCartao()
    } catch (err) {
      setErro(extrairMensagemErro(err))
    } finally {
      setEnviando(false)
    }
  }

  async function handleExcluirRegistro(vacinacaoId: string) {
    if (!window.confirm('Excluir este registro de vacinação?')) return
    setErro(null)
    try {
      await excluirVacinacao(vacinacaoId)
      await onAtualizarCartao()
    } catch (err) {
      setErro(extrairMensagemErro(err))
    }
  }

  return (
    <section className="card">
      <header className="cartao-header">
        <h2>Cartão de Vacinação</h2>
        <div>
          <strong>{cartao.usuario.nome}</strong>
          <span> - ID: {cartao.usuario.numero_identificacao}</span>
        </div>
      </header>

      <form onSubmit={handleSubmit} className="form-vacinacao">
        <div>
          <label htmlFor="select-vacina">Vacina</label>
          <select
            id="select-vacina"
            value={vacinaId}
            onChange={(e) => setVacinaId(e.target.value)}
            required
          >
            <option value="">Selecione uma vacina...</option>
            {vacinas.map((v) => (
              <option key={v.id} value={v.id}>
                {v.nome}
              </option>
            ))}
          </select>
        </div>

        <div>
          <label htmlFor="select-dose">Dose</label>
          <select
            id="select-dose"
            value={dose}
            onChange={(e) => setDose(e.target.value as DoseCodigo)}
            required
          >
            {DOSE_OPTIONS.map((opt) => (
              <option key={opt.value} value={opt.value}>
                {opt.label}
              </option>
            ))}
          </select>
        </div>

        <div>
          <label htmlFor="input-data-aplicacao">Data de aplicação</label>
          <input
            id="input-data-aplicacao"
            type="date"
            max={hojeISO()}
            value={dataAplicacao}
            onChange={(e) => setDataAplicacao(e.target.value)}
            required
          />
        </div>

        <button type="submit" disabled={enviando || vacinas.length === 0}>
          {enviando ? 'Registrando...' : 'Registrar Vacinação'}
        </button>
      </form>

      {erro && <p className="erro">{erro}</p>}

      {cartao.vacinacoes.length === 0 ? (
        <p className="vazio">Nenhuma vacina registrada neste cartão ainda.</p>
      ) : (
        <table className="tabela-cartao">
          <thead>
            <tr>
              <th>Vacina</th>
              <th>Dose</th>
              <th>Data</th>
              <th>Ação</th>
            </tr>
          </thead>
          <tbody>
            {cartao.vacinacoes.map((item) => (
              <tr key={item.id}>
                <td>{item.vacina_nome}</td>
                <td><span className="badge">{item.dose_display}</span></td>
                <td>{formatarDataBR(item.data_aplicacao)}</td>
                <td>
                  <button
                    type="button"
                    className="btn-perigo"
                    onClick={() => handleExcluirRegistro(item.id)}
                  >
                    Excluir
                  </button>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      )}
    </section>
  )
}
