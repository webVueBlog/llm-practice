import { defineConfig } from 'vitepress'
const lessons = [
  ['基础认知','从目标出发，发现未知方案','start'],
  ['提问技巧','让 AI 追问关键条件','ask'],
  ['实战案例','过亿条数据，如何提高写入效率','batch'],
  ['开源项目','从 README 判断是否适用','github'],
  ['AI 进阶','区分 MCP、Skill 和 Agent','tools'],
  ['提示词与最佳实践','用反例检验 AI 的结论','prompts']
]
export default defineConfig({
  lang:'zh-CN', title:'大模型实战指南', base:'/llm-practice/',
  description:'从一句业务需求开始，学会找方案、做实验、验结果。',
  themeConfig:{
    nav:[{text:'学习地图',link:'/'},{text:'开始学习',link:'/start'},{text:'提示词',link:'/prompts'}],
    sidebar:lessons.map(([name,title,url],i)=>({text:'0'+(i+1)+'　'+name,items:[{text:title,link:'/'+url}]})),
    outline:{label:'本节内容'}, docFooter:{prev:'上一节',next:'下一节'},
    sidebarMenuLabel:'课程目录',returnToTopLabel:'回到顶部',darkModeSwitchLabel:'切换主题',
    socialLinks:[{icon:'github',link:'https://github.com/webVueBlog/llm-practice'}],
    search:{provider:'local',options:{
      // Index each possible Chinese word start for MiniSearch's prefix queries.
      miniSearch:{options:{tokenize(text) {
        return (text.match(/[\p{L}\p{N}]+/gu) || []).flatMap(word =>
          [word, ...Array.from(word.matchAll(/\p{Script=Han}/gu))
            .filter(m => m.index > 0).map(m => word.slice(m.index))])
      }}},
      translations:{button:{buttonText:'搜索课程',buttonAriaLabel:'搜索课程'},modal:{noResultsText:'没有找到相关内容',resetButtonTitle:'清空搜索',footer:{selectText:'选择',navigateText:'切换',closeText:'关闭'}}}}}
  }
})
