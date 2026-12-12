---
layout: page
sidebar: false
title: 学习地图
---
<script setup>
import { withBase } from 'vitepress'
const chapters = [
 ['基础认知','说不出技术名，怎么找方案？','把一个工作难题写成 AI 能比较的任务。','start'],
 ['提问技巧','让 AI 先问对问题','用三个关键条件缩小方案范围。','ask'],
 ['实战案例','过亿条数据，如何提高写入效率？','先算本次要写多少，再判断怎么提速。','batch'],
 ['开源项目','这个项目值得试吗？','从 README 找到依据，识别使用限制。','github'],
 ['AI 进阶','MCP、Skill 和 Agent','用一份周报分清三者各自做什么。','tools'],
 ['提示词与最佳实践','AI 的答案经得住反例吗？','复制提问模板，用最小样例验证结论。','prompts']
]
</script>

<main class="atlas">
  <div class="intro">
    <div>
      <div class="kicker">大模型实战指南　 /　入门篇</div>
      <h1>从一个工作难题<br>学会<em>向 AI 找方案</em></h1>
      <p>不必先记住技术名。用具体场景提出问题，比较几种做法，再亲手验证 AI 的建议。</p>
      <a class="go" :href="withBase('/start.html')">开始第一课　→</a>
    </div>
    <div class="sample">
      <b>试着换一种问法</b>
      <p>“每天整理报表太慢了，怎么办？”</p>
      <hr>
      <b>给 AI 一点判断依据</b>
      <p>“我每天要合并 20 份表格，最怕漏掉一份。先问我一个会影响方案的问题，再比较两种做法，告诉我怎么检查有没有漏。”</p>
    </div>
  </div>
  <h2>学习地图</h2>
  <div class="chapters">
    <a v-for="([group,title,desc,id],i) in chapters" :key="id" class="chapter" :href="withBase('/'+id+'.html')">
      <div class="num"><span>0{{ i+1 }}　{{ group }}</span><span aria-hidden="true">↗</span></div>
      <h3>{{ title }}</h3><p>{{ desc }}</p>
    </a>
  </div>
</main>
