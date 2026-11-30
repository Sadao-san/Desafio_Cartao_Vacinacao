import { useState, type SubmitEvent } from 'react'
import { extrairMensagemErro, login, registrarConta } from '../services/api'

type LoginSectionProps = {
  onAuthSuccess: () => void
}

export default function LoginSection({ onAuthSuccess }: LoginSectionProps) {
  const [modoCadastro, setModoCadastro] = useState(false)
  const [username, setUsername] = useState('')
  const [password, setPassword] = useState('')
  const [erro, setErro] = useState<string | null>(null)
  const [enviando, setEnviando] = useState(false)

  async function handleSubmit(e: SubmitEvent<HTMLFormElement>) {
    e.preventDefault()
    if (!username.trim() || !password) return

    setErro(null)
    setEnviando(true)
    try {
      if (modoCadastro) {
        await registrarConta(username.trim(), password)
      } else {
        await login(username.trim(), password)
      }
      onAuthSuccess()
    } catch (err) {
      setErro(extrairMensagemErro(err))
    } finally {
      setEnviando(false)
    }
  }

  return (
    <div className="login-wrapper">
      <section className="card login-card">
        <h1>Cartão de Vacinação</h1>
        <p className="vazio" style={{ marginTop: 0, marginBottom: '1rem' }}>
          {modoCadastro
            ? 'Crie uma conta para acessar o sistema'
            : 'Faça login para gerenciar o cartão de vacinação'}
        </p>

        <form onSubmit={handleSubmit} className="form-stack">
          <div>
            <label htmlFor="login-username">Usuário</label>
            <input
              id="login-username"
              type="text"
              placeholder="Seu nome de usuário"
              value={username}
              onChange={(e) => setUsername(e.target.value)}
              required
            />
          </div>

          <div>
            <label htmlFor="login-password">Senha</label>
            <input
              id="login-password"
              type="password"
              placeholder="Mínimo 6 caracteres"
              minLength={6}
              value={password}
              onChange={(e) => setPassword(e.target.value)}
              required
            />
          </div>

          <button type="submit" disabled={enviando}>
            {enviando
              ? 'Aguarde...'
              : modoCadastro
                ? 'Criar conta e entrar'
                : 'Entrar'}
          </button>
        </form>

        {erro && <p className="erro">{erro}</p>}

        <button
          type="button"
          className="btn-link"
          onClick={() => {
            setModoCadastro((atual) => !atual)
            setErro(null)
          }}
        >
          {modoCadastro
            ? 'Já tem conta? Fazer login'
            : 'Não tem conta? Criar agora'}
        </button>
      </section>
    </div>
  )
}
