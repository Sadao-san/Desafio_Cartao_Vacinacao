import { useCallback, useEffect, useState } from 'react'
import './App.css'
import CartaoVacinacaoSection from './components/CartaoVacinacaoSection'
import UsuariosSection from './components/UsuariosSection'
import VacinasSection from './components/VacinasSection'
import {
  buscarCartao,
  estaAutenticado,
  extrairMensagemErro,
  listarUsuarios,
  listarVacinas,
  logout,
} from './services/api'
import LoginSection from './components/LoginSection'
import type { CartaoVacinacao, Usuario, Vacina } from './types'

export default function App() {
  const [autenticado, setAutenticado] = useState(estaAutenticado)

  const [vacinas, setVacinas] = useState<Vacina[]>([])
  const [usuarios, setUsuarios] = useState<Usuario[]>([])
  const [usuarioSelecionadoId, setUsuarioSelecionadoId] = useState<string | null>(null)
  const [cartao, setCartao] = useState<CartaoVacinacao | null>(null)
  const [carregandoCartao, setCarregandoCartao] = useState(false)
  const [erroGeral, setErroGeral] = useState<string | null>(null)

  const carregarVacinas = useCallback(async () => {
    const lista = await listarVacinas()
    setVacinas(lista)
  }, [])

  const carregarUsuarios = useCallback(async () => {
    const lista = await listarUsuarios()
    setUsuarios(lista)
  }, [])

  const carregarCartao = useCallback(async (id: string) => {
    setCarregandoCartao(true)
    try {
      const dados = await buscarCartao(id)
      setCartao(dados)
    } catch (err) {
      setErroGeral(extrairMensagemErro(err))
      setCartao(null)
    } finally {
      setCarregandoCartao(false)
    }
  }, [])

  useEffect(() => {
    if (!autenticado) return;
    let ativo = true

    async function carregarDadosIniciais() {
      try {
        const [listaVacinas, listaUsuarios] = await Promise.all([
          listarVacinas(),
          listarUsuarios(),
        ])
        if (ativo) {
          setVacinas(listaVacinas)
          setUsuarios(listaUsuarios)
        }
      } catch (err) {
        if (ativo) {
          setErroGeral(extrairMensagemErro(err))
        }
      }
    }

    void carregarDadosIniciais()
    return () => {
      ativo = false
    }
  }, [autenticado])

  function handleSelecionarUsuario(id: string) {
    setUsuarioSelecionadoId(id)
    void carregarCartao(id)
  }

  function handleLogout() {
    logout()
    setAutenticado(false)
    setVacinas([])
    setUsuarios([])
    setUsuarioSelecionadoId(null)
    setCartao(null)
    setErroGeral(null)
  }

  if (!autenticado) {
    return <LoginSection onAuthSuccess={() => setAutenticado(true)} />
  }

  return (
    <div className="container">
      <header className="app-header">
        <div>
          <h1>Cartão de Vacinação</h1>
          <p>Gerenciamento de pessoas, vacinas e doses aplicadas</p>
        </div>
        <button type="button" className="btn-perigo" onClick={handleLogout}>
          Sair
        </button>
      </header>

      {erroGeral && <p className="erro">{erroGeral}</p>}

      <main className="grid-principal">
        <aside className="coluna-esquerda">
          <UsuariosSection
            usuarios={usuarios}
            usuarioSelecionadoId={usuarioSelecionadoId}
            onSelecionar={handleSelecionarUsuario}
            onAtualizar={carregarUsuarios}
            onUsuarioExcluido={(id) => {
              if (usuarioSelecionadoId === id) {
                setUsuarioSelecionadoId(null)
                setCartao(null)
              }
            }}
          />
          <VacinasSection
            vacinas={vacinas}
            onAtualizar={async () => {
              await carregarVacinas()
              if (usuarioSelecionadoId) {
                await carregarCartao(usuarioSelecionadoId)
              }
            }}
          />
        </aside>

        <section className="coluna-direita">
          <CartaoVacinacaoSection
            key={usuarioSelecionadoId ?? 'none'}
            cartao={cartao}
            carregando={carregandoCartao}
            vacinas={vacinas}
            onAtualizarCartao={async () => {
              if (usuarioSelecionadoId) {
                await carregarCartao(usuarioSelecionadoId)
              }
            }}
          />
        </section>
      </main>
    </div>
  )
}
