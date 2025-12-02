import { useState } from 'react'
import axios from 'axios'
import ReactMarkdown from 'react-markdown'

function App() {
    const [input, setInput] = useState('')
    const [loading, setLoading] = useState(false)
    const [result, setResult] = useState(null)
    const [error, setError] = useState(null)

    const handleSubmit = async (e) => {
        e.preventDefault()
        if (!input.trim()) return

        setLoading(true)
        setError(null)
        setResult(null)

        try {
            // 1. Create Task
            const response = await axios.post('http://localhost:8000/generate', { text: input })
            const taskId = response.data.task_id

            // 2. Poll for status
            const interval = setInterval(async () => {
                try {
                    const statusRes = await axios.get(`http://localhost:8000/status/${taskId}`)
                    const status = statusRes.data.status

                    if (status === 'COMPLETED') {
                        setResult(statusRes.data.result)
                        setLoading(false)
                        clearInterval(interval)
                    } else if (status === 'FAILED') {
                        setError('Generation failed: ' + statusRes.data.result)
                        setLoading(false)
                        clearInterval(interval)
                    }
                } catch (err) {
                    setError('Error checking status')
                    setLoading(false)
                    clearInterval(interval)
                }
            }, 2000)

        } catch (err) {
            setError('Failed to start generation')
            setLoading(false)
        }
    }

    return (
        <div className="min-h-screen bg-slate-900 text-white flex flex-col items-center justify-center p-4 font-sans">
            <div className="max-w-3xl w-full space-y-8">
                <div className="text-center">
                    <h1 className="text-5xl font-extrabold text-transparent bg-clip-text bg-gradient-to-r from-purple-400 to-pink-600 mb-4">
                        AI Blog Generator
                    </h1>
                    <p className="text-slate-400 text-lg">
                        Turn your one-liner into a masterpiece.
                    </p>
                </div>

                <form onSubmit={handleSubmit} className="w-full">
                    <div className="relative group">
                        <div className="absolute -inset-1 bg-gradient-to-r from-purple-600 to-pink-600 rounded-lg blur opacity-25 group-hover:opacity-75 transition duration-1000 group-hover:duration-200"></div>
                        <div className="relative flex items-center bg-slate-800 rounded-lg leading-none">
                            <input
                                type="text"
                                value={input}
                                onChange={(e) => setInput(e.target.value)}
                                placeholder="Enter your topic here..."
                                className="w-full bg-transparent text-white p-4 focus:outline-none placeholder-slate-500"
                            />
                            <button
                                type="submit"
                                disabled={loading}
                                className="bg-purple-600 hover:bg-purple-700 text-white font-bold py-2 px-6 rounded-r-lg transition-colors disabled:opacity-50 disabled:cursor-not-allowed m-2"
                            >
                                {loading ? 'Generating...' : 'Generate'}
                            </button>
                        </div>
                    </div>
                </form>

                {error && (
                    <div className="bg-red-500/10 border border-red-500 text-red-500 p-4 rounded-lg">
                        {error}
                    </div>
                )}

                {result && (
                    <div className="bg-slate-800 p-8 rounded-lg shadow-2xl border border-slate-700 prose prose-invert max-w-none">
                        <ReactMarkdown>{result}</ReactMarkdown>
                    </div>
                )}
            </div>
        </div>
    )
}

export default App
