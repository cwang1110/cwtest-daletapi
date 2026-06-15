"use client";

import { FormEvent, useMemo, useState } from "react";

type ChatMessage = {
  role: "user" | "assistant";
  content: string;
};

const apiBaseUrl = process.env.NEXT_PUBLIC_API_BASE_URL ?? "http://localhost:8000";

export default function Home() {
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [token, setToken] = useState<string | null>(null);
  const [loginError, setLoginError] = useState("");
  const [message, setMessage] = useState("");
  const [messages, setMessages] = useState<ChatMessage[]>([
    {
      role: "assistant",
      content: "Ask for script content by title ID. Example: Please give me the script content of title ID 1234.",
    },
  ]);
  const [isLoggingIn, setIsLoggingIn] = useState(false);
  const [isSending, setIsSending] = useState(false);

  const canSend = useMemo(() => message.trim().length > 0 && !isSending, [message, isSending]);

  async function handleLogin(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    setLoginError("");
    setIsLoggingIn(true);

    try {
      const response = await fetch(`${apiBaseUrl}/auth/login`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ email, password }),
      });

      if (!response.ok) {
        throw new Error("Invalid email or password");
      }

      const data = (await response.json()) as { access_token: string };
      setToken(data.access_token);
    } catch (error) {
      setLoginError(error instanceof Error ? error.message : "Login failed");
    } finally {
      setIsLoggingIn(false);
    }
  }

  async function handleSend(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    const trimmedMessage = message.trim();
    if (!trimmedMessage || !token) {
      return;
    }

    setMessage("");
    setIsSending(true);
    setMessages((current) => [...current, { role: "user", content: trimmedMessage }]);

    try {
      const response = await fetch(`${apiBaseUrl}/chat`, {
        method: "POST",
        headers: {
          Authorization: `Bearer ${token}`,
          "Content-Type": "application/json",
        },
        body: JSON.stringify({ message: trimmedMessage }),
      });

      if (!response.ok) {
        throw new Error("The backend could not answer that request");
      }

      const data = (await response.json()) as { answer: string };
      setMessages((current) => [...current, { role: "assistant", content: data.answer }]);
    } catch (error) {
      setMessages((current) => [
        ...current,
        {
          role: "assistant",
          content: error instanceof Error ? error.message : "Something went wrong while sending the message.",
        },
      ]);
    } finally {
      setIsSending(false);
    }
  }

  return (
    <main className="flex min-h-screen bg-[#f7f9fc] text-[#032147]">
      <aside className="hidden w-72 border-r border-slate-200 bg-white px-6 py-6 lg:flex lg:flex-col">
        <div className="border-b border-slate-200 pb-5">
          <div className="h-1.5 w-16 rounded-sm bg-[#ecad0a]" />
          <h1 className="mt-4 text-xl font-semibold">Dalet Chat</h1>
          <p className="mt-2 text-sm leading-6 text-[#888888]">Retrieve Pyramid data from one focused chat workspace.</p>
        </div>
        <div className="mt-6 space-y-3 text-sm text-slate-600">
          <div className="rounded-md border border-slate-200 bg-slate-50 p-3">Supported now: script content by title ID.</div>
          <div className="rounded-md border border-slate-200 bg-slate-50 p-3">
            Backend: <span className="font-medium text-[#032147]">{apiBaseUrl}</span>
          </div>
        </div>
      </aside>

      <section className="flex min-w-0 flex-1 flex-col">
        <header className="flex h-16 items-center justify-between border-b border-slate-200 bg-white px-4 sm:px-6">
          <div>
            <p className="text-sm font-medium text-[#209dd7]">Pyramid retrieval</p>
            <h2 className="text-lg font-semibold">Chat</h2>
          </div>
          {token ? (
            <button
              className="rounded-md border border-slate-300 px-3 py-2 text-sm font-medium text-slate-700 hover:bg-slate-50"
              onClick={() => setToken(null)}
              type="button"
            >
              Sign out
            </button>
          ) : null}
        </header>

        {!token ? (
          <div className="flex flex-1 items-center justify-center px-4 py-10">
            <form className="w-full max-w-sm rounded-md border border-slate-200 bg-white p-6 shadow-sm" onSubmit={handleLogin}>
              <h3 className="text-xl font-semibold">Sign in</h3>
              <p className="mt-2 text-sm leading-6 text-[#888888]">Use the local app account configured for this environment.</p>

              <label className="mt-6 block text-sm font-medium" htmlFor="email">
                Email
              </label>
              <input
                className="mt-2 w-full rounded-md border border-slate-300 px-3 py-2 outline-none focus:border-[#209dd7] focus:ring-2 focus:ring-[#209dd7]/20"
                id="email"
                onChange={(event) => setEmail(event.target.value)}
                placeholder="Email from APP_USER_EMAIL"
                type="email"
                value={email}
              />

              <label className="mt-4 block text-sm font-medium" htmlFor="password">
                Password
              </label>
              <input
                className="mt-2 w-full rounded-md border border-slate-300 px-3 py-2 outline-none focus:border-[#209dd7] focus:ring-2 focus:ring-[#209dd7]/20"
                id="password"
                onChange={(event) => setPassword(event.target.value)}
                type="password"
                value={password}
              />

              {loginError ? <p className="mt-4 text-sm font-medium text-red-700">{loginError}</p> : null}

              <button
                className="mt-6 w-full rounded-md bg-[#753991] px-4 py-2.5 text-sm font-semibold text-white hover:bg-[#612f78] disabled:cursor-not-allowed disabled:bg-slate-300"
                disabled={isLoggingIn}
                type="submit"
              >
                {isLoggingIn ? "Signing in..." : "Sign in"}
              </button>
            </form>
          </div>
        ) : (
          <div className="flex min-h-0 flex-1 flex-col">
            <div className="min-h-0 flex-1 space-y-5 overflow-y-auto px-4 py-6 sm:px-6">
              {messages.map((item, index) => (
                <div className={item.role === "user" ? "flex justify-end" : "flex justify-start"} key={`${item.role}-${index}`}>
                  <div
                    className={
                      item.role === "user"
                        ? "max-w-[min(100%,42rem)] whitespace-pre-wrap rounded-md bg-[#032147] px-4 py-3 text-sm leading-6 text-white"
                        : "max-w-[min(100%,42rem)] whitespace-pre-wrap rounded-md border border-slate-200 bg-white px-4 py-3 text-sm leading-6 text-slate-800 shadow-sm"
                    }
                  >
                    {item.content}
                  </div>
                </div>
              ))}
              {isSending ? <p className="text-sm text-[#888888]">Retrieving from Dalet...</p> : null}
            </div>

            <form className="border-t border-slate-200 bg-white p-4 sm:p-6" onSubmit={handleSend}>
              <div className="mx-auto flex max-w-4xl gap-3">
                <textarea
                  className="min-h-12 flex-1 resize-none rounded-md border border-slate-300 px-3 py-3 text-sm leading-5 outline-none focus:border-[#209dd7] focus:ring-2 focus:ring-[#209dd7]/20"
                  onChange={(event) => setMessage(event.target.value)}
                  placeholder="Ask for script content by title ID..."
                  rows={2}
                  value={message}
                />
                <button
                  className="h-12 rounded-md bg-[#753991] px-5 text-sm font-semibold text-white hover:bg-[#612f78] disabled:cursor-not-allowed disabled:bg-slate-300"
                  disabled={!canSend}
                  type="submit"
                >
                  Send
                </button>
              </div>
            </form>
          </div>
        )}
      </section>
    </main>
  );
}
