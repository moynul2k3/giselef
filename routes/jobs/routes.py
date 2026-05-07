from fastapi import APIRouter, Depends, HTTPException, status

from app.auth import login_required
from applications.jobs.models import CancellationRequest, Post, Proposal, SavedPost, Task
from applications.jobs.schema import (
    CancellationRequestCreate,
    CancellationRequestUpdate,
    PostCreate,
    PostUpdate,
    ProposalCreate,
    ProposalUpdate,
    SavedPostCreate,
    SavedPostUpdate,
    TaskCreate,
    TaskUpdate,
    serialize_cancellation_request,
    serialize_post,
    serialize_proposal,
    serialize_saved_post,
    serialize_task,
)
from applications.user.models import User

router = APIRouter(tags=["Jobs"])


def _payload(data, fk_map: dict[str, str]) -> dict:
    raw = data.model_dump(exclude_unset=True)
    for source, target in fk_map.items():
        if source in raw:
            raw[target] = raw.pop(source)
    return raw


async def _get_or_404(model, resource_id: int, label: str):
    instance = await model.get_or_none(id=resource_id)
    if not instance:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"{label} not found")
    return instance


@router.post("/posts")
async def create_post(data: PostCreate, current_user: User = Depends(login_required)):
    post = await Post.create(**_payload(data, {"merchant_id": current_user.id, "va_id": "va_id"}))
    return {"message": "Post created successfully", "data": serialize_post(post)}


@router.get("/posts")
async def list_posts(current_user: User = Depends(login_required)):
    posts = await Post.all().order_by("-created_at")
    return [serialize_post(post) for post in posts]


@router.get("/posts/{post_id}")
async def get_post(post_id: int, current_user: User = Depends(login_required)):
    return serialize_post(await _get_or_404(Post, post_id, "Post"))


@router.patch("/posts/{post_id}")
async def update_post(post_id: int, data: PostUpdate, current_user: User = Depends(login_required)):
    post = await _get_or_404(Post, post_id, "Post")
    await Post.filter(id=post.id).update(**_payload(data, {"merchant_id": "merchant_id", "va_id": "va_id"}))
    return {"message": "Post updated successfully", "data": serialize_post(await Post.get(id=post.id))}


@router.delete("/posts/{post_id}")
async def delete_post(post_id: int, current_user: User = Depends(login_required)):
    post = await _get_or_404(Post, post_id, "Post")
    await post.delete()
    return {"message": "Post deleted successfully"}


@router.post("/tasks")
async def create_task(data: TaskCreate, current_user: User = Depends(login_required)):
    task = await Task.create(**_payload(data, {"post_id": "post_id"}))
    return {"message": "Task created successfully", "data": serialize_task(task)}


@router.get("/tasks")
async def list_tasks(current_user: User = Depends(login_required)):
    tasks = await Task.all().order_by("-created_at")
    return [serialize_task(task) for task in tasks]


@router.get("/tasks/{task_id}")
async def get_task(task_id: int, current_user: User = Depends(login_required)):
    return serialize_task(await _get_or_404(Task, task_id, "Task"))


@router.patch("/tasks/{task_id}")
async def update_task(task_id: int, data: TaskUpdate, current_user: User = Depends(login_required)):
    task = await _get_or_404(Task, task_id, "Task")
    await Task.filter(id=task.id).update(**_payload(data, {"post_id": "post_id"}))
    return {"message": "Task updated successfully", "data": serialize_task(await Task.get(id=task.id))}


@router.delete("/tasks/{task_id}")
async def delete_task(task_id: int, current_user: User = Depends(login_required)):
    task = await _get_or_404(Task, task_id, "Task")
    await task.delete()
    return {"message": "Task deleted successfully"}


@router.post("/proposals")
async def create_proposal(data: ProposalCreate, current_user: User = Depends(login_required)):
    proposal = await Proposal.create(**_payload(data, {"va_id": "va_id", "post_id": "post_id"}))
    return {"message": "Proposal created successfully", "data": serialize_proposal(proposal)}


@router.get("/proposals")
async def list_proposals(current_user: User = Depends(login_required)):
    proposals = await Proposal.all().order_by("-submitted_at")
    return [serialize_proposal(proposal) for proposal in proposals]


@router.get("/proposals/{proposal_id}")
async def get_proposal(proposal_id: int, current_user: User = Depends(login_required)):
    return serialize_proposal(await _get_or_404(Proposal, proposal_id, "Proposal"))


@router.patch("/proposals/{proposal_id}")
async def update_proposal(proposal_id: int, data: ProposalUpdate, current_user: User = Depends(login_required)):
    proposal = await _get_or_404(Proposal, proposal_id, "Proposal")
    await Proposal.filter(id=proposal.id).update(**_payload(data, {"va_id": "va_id", "post_id": "post_id"}))
    return {"message": "Proposal updated successfully", "data": serialize_proposal(await Proposal.get(id=proposal.id))}


@router.delete("/proposals/{proposal_id}")
async def delete_proposal(proposal_id: int, current_user: User = Depends(login_required)):
    proposal = await _get_or_404(Proposal, proposal_id, "Proposal")
    await proposal.delete()
    return {"message": "Proposal deleted successfully"}


@router.post("/saved-posts")
async def create_saved_post(data: SavedPostCreate, current_user: User = Depends(login_required)):
    saved_post = await SavedPost.create(**_payload(data, {"user_id": "user_id", "post_id": "post_id"}))
    return {"message": "Saved post created successfully", "data": serialize_saved_post(saved_post)}


@router.get("/saved-posts")
async def list_saved_posts(current_user: User = Depends(login_required)):
    saved_posts = await SavedPost.all().order_by("-saved_at")
    return [serialize_saved_post(saved_post) for saved_post in saved_posts]


@router.get("/saved-posts/{saved_post_id}")
async def get_saved_post(saved_post_id: int, current_user: User = Depends(login_required)):
    return serialize_saved_post(await _get_or_404(SavedPost, saved_post_id, "Saved post"))


@router.patch("/saved-posts/{saved_post_id}")
async def update_saved_post(saved_post_id: int, data: SavedPostUpdate, current_user: User = Depends(login_required)):
    saved_post = await _get_or_404(SavedPost, saved_post_id, "Saved post")
    await SavedPost.filter(id=saved_post.id).update(**_payload(data, {"user_id": "user_id", "post_id": "post_id"}))
    return {"message": "Saved post updated successfully", "data": serialize_saved_post(await SavedPost.get(id=saved_post.id))}


@router.delete("/saved-posts/{saved_post_id}")
async def delete_saved_post(saved_post_id: int, current_user: User = Depends(login_required)):
    saved_post = await _get_or_404(SavedPost, saved_post_id, "Saved post")
    await saved_post.delete()
    return {"message": "Saved post deleted successfully"}


@router.post("/cancellation-requests")
async def create_cancellation_request(data: CancellationRequestCreate, current_user: User = Depends(login_required)):
    item = await CancellationRequest.create(**_payload(data, {"va_id": "va_id", "post_id": "post_id"}))
    return {"message": "Cancellation request created successfully", "data": serialize_cancellation_request(item)}


@router.get("/cancellation-requests")
async def list_cancellation_requests(current_user: User = Depends(login_required)):
    items = await CancellationRequest.all().order_by("-created_at")
    return [serialize_cancellation_request(item) for item in items]


@router.get("/cancellation-requests/{request_id}")
async def get_cancellation_request(request_id: int, current_user: User = Depends(login_required)):
    return serialize_cancellation_request(await _get_or_404(CancellationRequest, request_id, "Cancellation request"))


@router.patch("/cancellation-requests/{request_id}")
async def update_cancellation_request(request_id: int, data: CancellationRequestUpdate, current_user: User = Depends(login_required)):
    item = await _get_or_404(CancellationRequest, request_id, "Cancellation request")
    await CancellationRequest.filter(id=item.id).update(**_payload(data, {"va_id": "va_id", "post_id": "post_id"}))
    return {
        "message": "Cancellation request updated successfully",
        "data": serialize_cancellation_request(await CancellationRequest.get(id=item.id)),
    }


@router.delete("/cancellation-requests/{request_id}")
async def delete_cancellation_request(request_id: int, current_user: User = Depends(login_required)):
    item = await _get_or_404(CancellationRequest, request_id, "Cancellation request")
    await item.delete()
    return {"message": "Cancellation request deleted successfully"}
