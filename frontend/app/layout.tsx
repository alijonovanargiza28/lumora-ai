import type { Metadata } from "next";
import "./style.css";
export const metadata: Metadata = { title: "LUMORA AI", description: "Intelligent Assistant & Knowledge Platform" };
export default function RootLayout({ children }: Readonly<{children: React.ReactNode}>) {
  return <html lang="en"><body>{children}</body></html>;
}
