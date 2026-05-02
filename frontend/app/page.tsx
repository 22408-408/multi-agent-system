'use client'

import { useState } from 'react'

export default function Home() {

  const [task, setTask] = useState('')
  const [result, setResult] = useState<any>(null)

  const runTask = async () => {

    const res = await fetch('http://localhost:8000/run', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json'
      },
      body: JSON.stringify({ task })
    })

    const data = await res.json()

    setResult(data)
  }

  return (
    <div className="p-10 space-y-4">

      <h1 className="text-3xl font-bold">
        Multi Agent System
      </h1>

      <textarea
        className="border p-4 w-full"
        rows={5}
        value={task}
        onChange={(e) => setTask(e.target.value)}
      />

      <button
        className="bg-black text-white px-4 py-2"
        onClick={runTask}
      >
        Run
      </button>

      {
        result && (
          <pre>
            {JSON.stringify(result, null, 2)}
          </pre>
        )
      }

    </div>
  )
}
