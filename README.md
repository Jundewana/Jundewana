<img src="assets/p3r/banner.svg" alt="Muhamad Arjun Dewana. Retrieval and AI agents for Indonesian text" width="100%"/>
<p><a href="#thesis"><img src="assets/p3r/menu-thesis.svg" alt="Go to thesis" width="25%"/></a><a href="#work"><img src="assets/p3r/menu-work.svg" alt="Go to work" width="25%"/></a><a href="#papers"><img src="assets/p3r/menu-papers.svg" alt="Go to papers" width="25%"/></a><a href="#tools"><img src="assets/p3r/menu-tools.svg" alt="Go to tools" width="25%"/></a></p>

I'm Muhamad Arjun Dewana. I work on language models for Indonesian text, mostly retrieval-augmented generation, and right now I'm building AI agents at PT Tradco Energi Indonesia that take over parts of the company's daily work. Before that I spent a year in BRIN's NLP research group.

[Portfolio](https://jundewana.github.io/Portofolio/)&emsp;[Email](mailto:arjuna.dewana@gmail.com)&emsp;[LinkedIn](https://www.linkedin.com/in/jundewana/)&emsp;[X](https://twitter.com/JunDewana)&emsp;[Instagram](https://www.instagram.com/jundewana/)

<a name="thesis"></a>

## <img src="assets/p3r/h-thesis.svg" alt="Thesis" width="100%"/>

**GraphRAG for Indonesian maritime law.** Legal questions are rarely answered by one article. Plain vector search kept retrieving the wrong pieces, so I split each regulation into its own knowledge graph and let retrieval walk across them.

<a href="https://github.com/Jundewana/web_ta_maritim"><img src="assets/p3r/thesis.svg" alt="Context recall. Fisheries: GraphRAG 0.94, naive RAG 0.43. Shipping: GraphRAG 0.99, naive RAG 0.20" width="100%"/></a>

<sub>Context recall on 200 scenario questions from Supreme Court rulings. GraphRAG is MiniRAG with per-regulation graphs, naive RAG uses FAISS. Evaluated with RAGAS on BRIN HPC.</sub>

Read the [code](https://github.com/Jundewana/web_ta_maritim) and the [prompts](https://github.com/Jundewana/prompt_ta). The dataset, Pelayaran-QA, is registered with the Ministry of Law.

<a name="work"></a>

## <img src="assets/p3r/h-work.svg" alt="Work" width="100%"/>

**[racik-reels](https://github.com/Jundewana/racik-reels)** turns raw footage and one line of Indonesian into a reel. I didn't trust an LLM to edit video directly, so it only writes the plan; code renders and checks it.

<details>
<summary>How racik-reels works</summary>
<br/>

<img src="racik.svg" alt="racik-reels pipeline: footage, LLM plan, FFmpeg render, checks, 9:16 reel. 236 tests" width="100%"/>

</details>

<br/>

Smaller things:

- [CV-LicensePlateDetection](https://github.com/Jundewana/CV-LicensePlateDetection): YOLOv8 plate detector, trained with Roboflow data
- [Chatbot_Netradapt](https://github.com/Jundewana/Chatbot_Netradapt): chatbot and quiz tool for visually impaired students
- [HotelManagementSystem](https://github.com/Jundewana/HotelManagementSystem): bookings, check-ins and billing in PHP
- [botdiscordAI](https://github.com/Jundewana/botdiscordAI): my first LLM project, a Discord bot from 2023

<a name="papers"></a>

## <img src="assets/p3r/h-papers.svg" alt="Papers" width="100%"/>

- **Adapting GraphRAG for Scenario-Based Question Answering in Indonesian Maritime Law**. IC3INA 2026
- **Perancangan Media Pembelajaran Algoritma Sorting dan Queue menggunakan Pixel Game Maker MV**. Jurnal Tekno Kompak, 2024
- **Perspektif Islam dalam Game Persona 4 Golden**. Edudeena, 2024

<a name="tools"></a>

## <img src="assets/p3r/h-tools.svg" alt="Tools" width="100%"/>

**LLM and NLP:** Python, GraphRAG, FAISS, RAGAS, Ollama, LiteLLM<br/>
**Vision and media:** OpenCV, YOLOv8, FFmpeg, Remotion<br/>
**Apps and infra:** FastAPI, React, Node.js, Linux, SLURM

<br/>

<details>
<summary>GitHub activity</summary>
<br/>

<img src="dist/stats.svg" alt="Contributions, active days and streaks over the last 12 months, with a heatmap" width="100%"/>

<img src="dist/languages.svg" alt="Most used languages in my public repositories" width="100%"/>

<sub>Languages are the average share per public repo, without HTML, CSS and notebooks.</sub>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="dist/snake.svg"/>
  <img src="dist/snake-light.svg" alt="Animated snake eating my contribution graph" width="100%"/>
</picture>

<sub>Refreshed every 6 hours through GitHub Actions.</sub>

</details>
