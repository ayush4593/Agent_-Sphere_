const test=require("node:test"),assert=require("node:assert/strict"),request=require("supertest"),app=require("../index");
test("health endpoint responds",async()=>{const r=await request(app).get("/api/health");assert.equal(r.status,200);assert.equal(r.body.status,"ok");});
test("protected endpoints reject missing token",async()=>{const r=await request(app).get("/api/agents");assert.equal(r.status,401);});
