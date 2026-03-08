/// <reference path="../pb_data/types.d.ts" />
migrate((app) => {
  const collection = app.findCollectionByNameOrId("pbc_2334029096")

  // update collection data
  unmarshal({
    "name": "categories"
  }, collection)

  return app.save(collection)
}, (app) => {
  const collection = app.findCollectionByNameOrId("pbc_2334029096")

  // update collection data
  unmarshal({
    "name": "Categories"
  }, collection)

  return app.save(collection)
})
