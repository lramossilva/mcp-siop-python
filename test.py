import json, asyncio, os
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
async def main():
 p=StdioServerParameters(command='siop-mcp',args=[],env={**os.environ,'SIOP_PREAQUECER':'nenhum','SIOP_HTTP_TIMEOUT':'25','SIOP_HTTP_MAX_RETRIES':'0','SIOP_CACHE_DIR':os.path.abspath('cache-test')})
 async with stdio_client(p) as (read,write):
  async with ClientSession(read,write) as c:
   i=await c.initialize();print('HANDSHAKE',i.model_dump_json(),flush=True)
   tools=await c.list_tools(); print('TOOLS',[t.name for t in tools.tools],flush=True)
   r=await c.call_tool('siop_consultar_execucao',{'exercicio':2025,'orgao':'36000','metricas':['dotacao_inicial','dotacao_atual','empenhado','liquidado','pago']}); print('RESULT',r.model_dump_json(),flush=True)
asyncio.run(main())
