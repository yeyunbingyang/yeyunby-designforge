# Backend Business Modules

所有业务模块属于同一个 FastAPI 服务，不拆分为独立服务。

模块边界：dashboard、styles、design_systems、pages、components、motions、sources、research、ai、settings。每个模块按实际复杂度逐步增加 router、schemas、models、repository 和 service。跨模块流程放在 services 层，数据库访问通过 repositories 统一管理。

resources 统一处理入库、目录检索、交互案例和独立实例的关联及文件读取。数据库访问由 database/repositories/catalog.py 承担。详见[资源接口](../../../../docs/architecture/resource-model-v2.md)。
