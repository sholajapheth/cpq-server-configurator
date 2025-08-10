import React from "react";
import Head from "next/head";
import { ServerConfigurator } from "@/components/ServerConfigurator";

export default function Home() {
  return (
    <>
      <Head>
        <title>Server Rental Configurator</title>
        <meta
          name="description"
          content="Configure and quote your data center server rental"
        />
        <meta name="viewport" content="width=device-width, initial-scale=1" />
        <link rel="icon" href="/favicon.ico" />
        <link
          rel="stylesheet"
          href="https://fonts.googleapis.com/css?family=Roboto:300,400,500,700&display=swap"
        />
      </Head>
      <main>
        <ServerConfigurator />
      </main>
    </>
  );
}
