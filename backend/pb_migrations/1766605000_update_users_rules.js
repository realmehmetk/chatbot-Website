/// <reference path="../pb_data/types.d.ts" />
migrate((app) => {
  const collection = app.findCollectionByNameOrId("users")

  // Herkesin kullanıcı profillerini (isim, avatar vb.) görmesine izin ver
  collection.viewRule = "" 
  
  app.save(collection)
}, (app) => {
  const collection = app.findCollectionByNameOrId("users")

  // Varsayılan kurala geri dön (sadece kullanıcı kendisini görebilir)
  collection.viewRule = "id = @request.auth.id" 
  
  app.save(collection)
})
